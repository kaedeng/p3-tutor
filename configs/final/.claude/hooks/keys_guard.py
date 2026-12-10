"""The keys guard: a PreToolUse hook that keeps the answer keys in keys/ away
from the tutor's main conversation.

Claude Code runs this script before every Read, Grep, Glob, Bash and
PowerShell call (the matcher in .claude/settings.json) and sends the call as
JSON on stdin. Exit 0 lets the call go ahead; exit 2 blocks it, and Claude sees
the message written to stderr.

Who may read keys/, and why:
- grader: grades a submission against its key, the one job that needs it.
- quiz-reviewer: answers a draft quiz cold, then checks its answers against
  the key the quiz skill just wrote.
- grade-reviewer: checks each verdict in a draft grades file against the key.
Each runs only inside a quiz or grade job, never when the tutor answers a
learner. Every other caller is blocked: the main conversation, which carries no
agent_type, and every other subagent.

What it catches: a path with a "keys" folder in it, written as keys/0001.json,
./keys/0001.json, keys\\0001.json, an absolute path or in any letter case; a
Grep over the whole workspace, which would search keys/ too; a shell command
that names keys/, searches recursively, or reads through a wildcard folder
such as */0001.json.
Known gaps, accepted: a shell command that builds the folder name at run time
(such as "k" + "eys"), and a shell command run from inside keys/ itself.

Input it cannot read is blocked on purpose, and the hook's entry in
settings.json sets "onFailure": "block", so a crash blocks too.
"""

import json
import re
import sys

ALLOWED = {"grader", "quiz-reviewer", "grade-reviewer"}

# A path component named "keys": preceded by the start, a separator, a quote
# or a space, and followed by a separator, a wildcard, a quote, a space or the
# end. "monkeys/" and "api_keys/" do not match.
KEYS_PART = re.compile(r"""(?:^|[/\s"'=(])keys(?:[/\s"'*?)\];,|&]|$)""", re.IGNORECASE)

# Shell commands that read file contents across folders without naming them.
RECURSIVE_READ = re.compile(
    r"""\bgrep\b[^|;&]*\s-[a-zA-Z]*[rR]"""  # grep -r, grep -rn, grep -R
    r"""|\brg\b"""  # ripgrep searches recursively by default
    r"""|\bfindstr\b[^|;&]*\s/s\b"""  # findstr /s
    r"""|-Recurse\b"""  # PowerShell: Get-ChildItem -Recurse, Select-String
    r"""|(?:^|[\s"'=(])\*+[/\\]""",  # a wildcard folder, such as */0001.json
    re.IGNORECASE,
)

MESSAGE = (
    "Blocked by the keys guard: the answer keys in keys/ are readable only by "
    "the grader, quiz-reviewer and grade-reviewer subagents. "
    "Do this without the key: to grade, hand the submission to the grader "
    "subagent; to search, name the folder you need, such as lessons/ or quizzes/."
)


def norm(text):
    """Forward slashes, so Windows paths match the same pattern."""
    return str(text or "").replace("\\", "/")


def names_keys(text):
    return bool(KEYS_PART.search(norm(text)))


def is_workspace_root(path, cwd):
    """True when a search path covers the whole workspace, keys/ included."""
    p = norm(path).strip().rstrip("/")
    if p in ("", ".", "./", "*", "**"):
        return True
    c = norm(cwd).strip().rstrip("/")
    return bool(c) and p.lower() == c.lower()


def reaches_keys(tool, args, cwd):
    if tool == "Read":
        return names_keys(args.get("file_path"))
    if tool == "Glob":
        return names_keys(args.get("pattern")) or names_keys(args.get("path"))
    if tool == "Grep":
        if names_keys(args.get("path")) or names_keys(args.get("glob")):
            return True
        return is_workspace_root(args.get("path"), cwd)
    if tool in ("Bash", "PowerShell"):
        command = norm(args.get("command"))
        return names_keys(command) or bool(RECURSIVE_READ.search(command))
    return False


def decide(data):
    """Return 0 to allow the call, 2 to block it."""
    if not isinstance(data, dict):
        return 2
    if data.get("agent_type") in ALLOWED:
        return 0
    args = data.get("tool_input")
    if not isinstance(args, dict):
        args = {}
    if reaches_keys(data.get("tool_name"), args, data.get("cwd")):
        return 2
    return 0


def main():
    try:
        data = json.loads(sys.stdin.read())
    except (ValueError, UnicodeDecodeError):
        sys.stderr.write("Blocked by the keys guard: it could not read the hook input.\n")
        return 2
    code = decide(data)
    if code == 2:
        sys.stderr.write(MESSAGE + "\n")
    return code


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as error:  # decide on purpose, never crash open
        sys.stderr.write("Blocked by the keys guard after an error: %s\n" % error)
        sys.exit(2)
