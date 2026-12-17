#!/usr/bin/env python3
"""PreToolUse guard: denies a short list of actions that are hard to undo.

It is a safety net against mistakes, not a sandbox: a script or an alias can get around it.
"""
import json
import re
import shlex
import sys

SECRET_SAMPLES = (".example", ".sample", ".template")
FORBIDDEN_TRAILER = re.compile(r"co-authored-by:|generated with \[?claude", re.IGNORECASE)
HEREDOC = re.compile(r"<<-?\s*(['\"]?)(\w+)\1.*?\n.*?^\s*\2\b", re.DOTALL | re.MULTILINE)
GIT_OPTIONS_WITH_VALUE = {"-C", "-c", "--git-dir", "--work-tree", "--namespace"}


def split_lines(command):
    """Turns newlines outside quotes into ';' so each line is its own segment."""
    out, quote, escaped = [], None, False
    for char in command:
        if escaped:
            escaped = False
        elif char == "\\" and quote != "'":
            escaped = True
        elif quote:
            quote = None if char == quote else quote
        elif char in "'\"":
            quote = char
        elif char == "\n":
            char = ";"
        out.append(char)
    return "".join(out)


def segments(command):
    lexer = shlex.shlex(split_lines(HEREDOC.sub("", command)), posix=True, punctuation_chars=";&|()")
    lexer.whitespace_split = True
    current = []
    for token in lexer:
        if token and set(token) <= set(";&|()"):
            yield current
            current = []
        else:
            current.append(token)
    yield current


def git_call(words):
    """Returns (subcommand, arguments) when the segment runs git, else None."""
    i = 0
    while i < len(words) and re.match(r"\w+=", words[i]):
        i += 1
    if i >= len(words) or words[i] != "git":
        return None
    i += 1
    while i < len(words) and words[i].startswith("-"):
        i += 2 if words[i] in GIT_OPTIONS_WITH_VALUE else 1
    return (words[i], words[i + 1:]) if i < len(words) else None


def check_command(command):
    try:
        calls = [git_call(words) for words in segments(command)]
    except ValueError:
        return None
    for call in filter(None, calls):
        name, args = call
        short = [a for a in args if re.match(r"-[a-zA-Z]+$", a)]
        if name == "push" and ("--force" in args or any("f" in a for a in short)
                               or any(a.startswith("+") for a in args)):
            return "Force push is not allowed. After a rebase of your own branch use --force-with-lease."
        if name == "reset" and "--hard" in args:
            return "git reset --hard discards work. Use git stash or git restore on specific paths."
        if name == "commit" and FORBIDDEN_TRAILER.search(command):
            return "Commit messages carry no co-author or AI trailer."
    return None


def check_path(path):
    parts = path.replace("\\", "/").split("/")
    name = parts[-1]
    if (name == ".env" or name.startswith(".env.")) and not name.endswith(SECRET_SAMPLES):
        return f"{name} holds secrets: ask the user to edit it."
    if "pki" in parts[:-1] and "private" in parts[:-1]:
        return "Private keys are not edited by the agent."
    return None


def main():
    try:
        event = json.load(sys.stdin)
    except ValueError:
        return
    tool_input = event.get("tool_input") or {}
    if event.get("tool_name") == "Bash":
        reason = check_command(tool_input.get("command") or "")
    else:
        reason = check_path(tool_input.get("file_path") or "")
    if reason:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse",
                                                 "permissionDecision": "deny",
                                                 "permissionDecisionReason": reason}}))


if __name__ == "__main__":
    main()
