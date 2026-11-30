"""Tests for token_cost.py. Run: python3 -m unittest discover -s scripts/agents -p 'test_*.py'"""

from __future__ import annotations

import json
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

import token_cost as tc


class FakeOllama(BaseHTTPRequestHandler):
    reply: dict = {}
    last_body: dict = {}

    def do_POST(self):
        FakeOllama.last_body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        body = json.dumps(FakeOllama.reply).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


class TokenCostTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.log = self.tmp / "token_cost.jsonl"

    def test_ns_converted_to_ms_and_missing_is_none(self):
        self.assertEqual(tc.ns_to_ms(2_500_000_000), 2500.0)
        self.assertIsNone(tc.ns_to_ms(None))

    def test_ollama_record_keeps_counts_and_not_prompt_text(self):
        rec = tc.ollama_record("item-1", "developer", "qwen", {
            "prompt_eval_count": 120, "eval_count": 30, "total_duration": 1_500_000_000,
            "response": "secret answer"}, ts="2026-11-30T00:00:00+00:00")
        self.assertEqual((rec["prompt_tokens"], rec["completion_tokens"], rec["duration_ms"]), (120, 30, 1500.0))
        self.assertNotIn("secret answer", json.dumps(rec))

    def test_missing_counts_are_null_not_zero(self):
        rec = tc.ollama_record("i", "a", "m", {}, ts="t")
        self.assertIsNone(rec["prompt_tokens"])
        self.assertIsNone(tc.total_of(rec))

    def test_count_at_the_context_ceiling_is_rejected(self):
        rec = tc.ollama_record("i", "a", "m", {"prompt_eval_count": 4096, "eval_count": 1}, ts="t", num_ctx=4096)
        self.assertTrue(rec["truncated"])
        self.assertIsNone(rec["prompt_tokens"])
        self.assertIsNone(tc.total_of(rec))

    def test_harness_record_total_is_used(self):
        rec = tc.harness_record("i", "qa", "harness", 900, 4, 1200.0, ts="t")
        self.assertEqual(tc.total_of(rec), 900)

    def test_report_groups_and_counts_unverified(self):
        recs = [
            tc.harness_record("ITEM-1", "developer", "harness", 100, 2, 1000.0, ts="2026-11-30T01:00:00+00:00"),
            tc.harness_record("ITEM-1", "developer", "harness", None, 1, None, ts="2026-11-30T02:00:00+00:00"),
            tc.harness_record("ITEM-1", "reviewer", "harness", 50, 1, 500.0, ts="2026-11-30T03:00:00+00:00"),
        ]
        text = tc.report(recs, since=None)
        self.assertIn("| ITEM-1 | developer | 2 | 100 | 1 | 1.0 |", text)
        self.assertIn("| ITEM-1 | reviewer | 1 | 50 | 0 | 0.5 |", text)

    def test_report_since_filters_old_records(self):
        recs = [tc.harness_record("OLD", "a", "manual", 10, 0, None, ts="2026-01-01T00:00:00+00:00")]
        self.assertIn("| — | — | 0 |", tc.report(recs, since="2026-11-01"))

    def test_num_predict_is_sent_as_option(self):
        FakeOllama.reply = {"response": "x"}
        server = HTTPServer(("127.0.0.1", 0), FakeOllama)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        try:
            tc.ollama_generate(f"http://127.0.0.1:{server.server_port}", "m", "p", num_predict=1)
        finally:
            server.shutdown()
        self.assertEqual(FakeOllama.last_body["options"], {"num_ctx": tc.DEFAULT_NUM_CTX, "num_predict": 1})

    def test_local_ollama_call_end_to_end_logs_counts_only(self):
        FakeOllama.reply = {"response": "ok", "prompt_eval_count": 7, "eval_count": 3, "total_duration": 2_000_000}
        server = HTTPServer(("127.0.0.1", 0), FakeOllama)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        try:
            host = f"http://127.0.0.1:{server.server_port}"
            reply = tc.ollama_generate(host, "qwen", "hello")
            tc.append(self.log, tc.ollama_record("ITEM-2", "developer", "qwen", reply, ts="t"))
        finally:
            server.shutdown()
        rows = tc.read_log(self.log)
        self.assertEqual((rows[0]["prompt_tokens"], rows[0]["completion_tokens"], rows[0]["duration_ms"]), (7, 3, 2.0))
        self.assertNotIn("hello", self.log.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
