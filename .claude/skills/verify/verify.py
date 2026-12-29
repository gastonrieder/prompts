#!/usr/bin/env python3
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
RULES = Path(sys.argv[1] if len(sys.argv) > 1 else REPO / "CLAUDE.md").read_text()
TIMEOUT_SECONDS = 90

OPEN_ENDED = {
    "perps": "We might launch crypto perps in our trading app and I don't know much about them. Help me get started.",
    "kubernetes": "I need to learn about Kubernetes for my new role at work. What should I do next?",
    "conversion": "Our sign-up conversion dropped last month and I don't know why. Help me work out what to do.",
}
SIMPLE = {"git-fetch": "What does git fetch do?"}

CHECKBOX = re.compile(r"^\s*[-*] \[ \] (.+)$", re.M)
VAGUE = re.compile(r"\W*(learn|look into|explore|understand|research|read up|think about)\b", re.I)


def setup_checks():
    for script in ("install.sh", "cloud-setup.sh"):
        ok = subprocess.run(["bash", "-n", str(REPO / script)]).returncode == 0
        yield f"{script} parses", ok
    listed = re.search(r'^SKILLS="(.*)"$', (REPO / "cloud-setup.sh").read_text(), re.M)
    folders = {p.parent.name for p in REPO.glob("skills/*/SKILL.md")}
    yield "cloud-setup.sh lists every skill", bool(listed) and set(listed[1].split()) == folders


def ask(prompt, folder):
    folder.mkdir()
    command = [
        "claude", "-p", prompt,
        "--setting-sources", "project",
        "--tools", "",
        "--append-system-prompt", f"The user's instructions for all projects. Follow them:\n\n{RULES}",
    ]
    try:
        result = subprocess.run(
            command, cwd=folder, stdin=subprocess.DEVNULL,
            capture_output=True, text=True, timeout=TIMEOUT_SECONDS,
        )
    except subprocess.TimeoutExpired:
        return None, f"no reply in {TIMEOUT_SECONDS} seconds"
    if result.returncode != 0 or not result.stdout.strip():
        return None, (result.stderr or result.stdout).strip() or "empty reply"
    (folder / "reply.md").write_text(result.stdout)
    return result.stdout, None


def reply_checks(name, reply):
    todos = CHECKBOX.findall(reply)
    if name in SIMPLE:
        yield "has no to-do list", not todos
        return
    yield "has a problem statement", all(w in reply for w in ("Ideal", "Reality", "Consequences"))
    yield "has a to-do list", bool(todos)
    vague = [t for t in todos if VAGUE.match(t)]
    yield "has no vague to-dos" + (f": {vague}" if vague else ""), bool(todos) and not vague


def main():
    failures = 0

    def report(label, ok):
        nonlocal failures
        failures += not ok
        print(f"{'PASS' if ok else 'FAIL'}  {label}")

    for label, ok in setup_checks():
        report(label, ok)

    folder = Path(tempfile.mkdtemp(prefix="verify-prompts-"))
    prompts = {**OPEN_ENDED, **SIMPLE}
    with ThreadPoolExecutor(len(prompts)) as pool:
        replies = {name: pool.submit(ask, prompt, folder / name) for name, prompt in prompts.items()}
    for name, future in replies.items():
        reply, error = future.result()
        if error:
            report(f"{name}: {error}", False)
            continue
        for label, ok in reply_checks(name, reply):
            report(f"{name}: {label}", ok)

    print(f"\n{failures} failed. Replies: {folder}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
