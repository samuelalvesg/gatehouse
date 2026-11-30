#!/usr/bin/env python3
"""Token and time cost per item and per agent. Standard library only.

Subcommands:
  ollama   send a prompt (stdin) to a local Ollama model, print the answer, log the counts
  record   log a Claude subagent run from the harness figures (tokens, tool calls, duration)
  report   Markdown table per item and agent from the log

The log (one JSON object per line) holds counts and timings only, never prompt or answer text.
A missing count is stored as null and reported as NOT VERIFIED, never as zero.

Usage:
  python3 scripts/agents/token_cost.py ollama --item ID --agent NAME --model M < prompt.txt
  python3 scripts/agents/token_cost.py record --item ID --agent NAME --source harness --tokens N --tools N
  python3 scripts/agents/token_cost.py report [--since YYYY-MM-DD] [--log PATH]
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
import urllib.request
from pathlib import Path

DEFAULT_LOG = Path("scripts/out/token_cost.jsonl")
DEFAULT_HOST = "http://localhost:11434"
SOURCES = ("ollama", "harness", "manual")
DEFAULT_NUM_CTX = 32768


def ns_to_ms(value: int | None) -> float | None:
    return None if value is None else round(value / 1_000_000, 1)


def ollama_generate(host: str, model: str, prompt: str, timeout: int = 300,
                    num_predict: int | None = None, num_ctx: int = DEFAULT_NUM_CTX) -> dict:
    payload: dict = {"model": model, "prompt": prompt, "stream": False}
    payload["options"] = {"num_ctx": num_ctx}
    if num_predict is not None:
        payload["options"]["num_predict"] = num_predict
    body = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(f"{host.rstrip('/')}/api/generate", data=body,
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def is_truncated(prompt_tokens: int | None, num_ctx: int) -> bool:
    """Ollama silently cuts a prompt that does not fit; a count at the ceiling is not the prompt size."""
    return prompt_tokens is not None and prompt_tokens >= num_ctx - 8


def ollama_record(item: str, agent: str, model: str, reply: dict, ts: str | None = None,
                  num_ctx: int = DEFAULT_NUM_CTX) -> dict:
    prompt_tokens = reply.get("prompt_eval_count")
    truncated = is_truncated(prompt_tokens, num_ctx)
    return {
        "ts": ts or dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "item": item, "agent": agent, "source": "ollama", "model": model,
        "prompt_tokens": None if truncated else prompt_tokens,
        "num_ctx": num_ctx, "truncated": truncated,
        "completion_tokens": reply.get("eval_count"),
        "tools": None,
        "duration_ms": ns_to_ms(reply.get("total_duration")),
    }


def harness_record(item: str, agent: str, source: str, tokens: int | None, tools: int | None,
                   duration_ms: float | None, ts: str | None = None) -> dict:
    return {
        "ts": ts or dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "item": item, "agent": agent, "source": source, "model": None,
        "prompt_tokens": None, "completion_tokens": None,
        "total_tokens": tokens, "tools": tools, "duration_ms": duration_ms,
    }


def append(log: Path, record: dict) -> None:
    log.parent.mkdir(parents=True, exist_ok=True)
    with log.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(record, ensure_ascii=False) + "\n")


def total_of(rec: dict) -> int | None:
    if rec.get("total_tokens") is not None:
        return rec["total_tokens"]
    p, c = rec.get("prompt_tokens"), rec.get("completion_tokens")
    return None if p is None or c is None else p + c


def report(records: list[dict], since: str | None) -> str:
    if since:
        records = [r for r in records if r.get("ts", "")[:10] >= since]
    groups: dict[tuple[str, str], dict] = {}
    for r in records:
        key = (r.get("item", "?"), r.get("agent", "?"))
        g = groups.setdefault(key, {"calls": 0, "tokens": 0, "unverified": 0, "ms": 0.0})
        g["calls"] += 1
        t = total_of(r)
        if t is None:
            g["unverified"] += 1
        else:
            g["tokens"] += t
        if r.get("duration_ms") is not None:
            g["ms"] += r["duration_ms"]
    lines = ["| Item | Agent | Calls | Tokens | Unverified calls | Time (s) |",
             "|---|---|---|---|---|---|"]
    for (item, agent), g in sorted(groups.items()):
        lines.append(f"| {item} | {agent} | {g['calls']} | {g['tokens']} | {g['unverified']} | {g['ms'] / 1000:.1f} |")
    if not groups:
        lines.append("| — | — | 0 | 0 | 0 | 0.0 |")
    return "\n".join(lines) + "\n"


def read_log(log: Path) -> list[dict]:
    if not log.exists():
        return []
    return [json.loads(line) for line in log.read_text(encoding="utf-8").splitlines() if line.strip()]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--log", type=Path, default=DEFAULT_LOG)
    sub = ap.add_subparsers(dest="cmd", required=True)
    o = sub.add_parser("ollama")
    o.add_argument("--item", required=True)
    o.add_argument("--agent", required=True)
    o.add_argument("--model", required=True)
    o.add_argument("--host", default=DEFAULT_HOST)
    o.add_argument("--num-ctx", type=int, default=DEFAULT_NUM_CTX)
    o.add_argument("--num-predict", type=int, help="cap the generated tokens (use 1 to measure prompt size only)")
    r = sub.add_parser("record")
    r.add_argument("--item", required=True)
    r.add_argument("--agent", required=True)
    r.add_argument("--source", choices=("harness", "manual"), required=True)
    r.add_argument("--tokens", type=int)
    r.add_argument("--tools", type=int)
    r.add_argument("--duration-ms", type=float)
    rep = sub.add_parser("report")
    rep.add_argument("--since")
    args = ap.parse_args(argv)

    if args.cmd == "ollama":
        prompt = sys.stdin.read()
        reply = ollama_generate(args.host, args.model, prompt, num_predict=args.num_predict, num_ctx=args.num_ctx)
        record = ollama_record(args.item, args.agent, args.model, reply, num_ctx=args.num_ctx)
        append(args.log, record)
        print(reply.get("response", ""))
        if record["truncated"]:
            print(f"truncated: the prompt reached num_ctx={args.num_ctx}; count recorded as null", file=sys.stderr)
            return 1
    elif args.cmd == "record":
        append(args.log, harness_record(args.item, args.agent, args.source, args.tokens, args.tools, args.duration_ms))
    else:
        print(report(read_log(args.log), args.since), end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
