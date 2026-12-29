---
name: verify
description: Checks that Claude follows the rules in CLAUDE.md and that every skill gets installed. Run it after changing CLAUDE.md, a skill or a setup script.
---

# Verify

Run from the repo root:

```bash
python3 .claude/skills/verify/verify.py
```

The script checks two things:

- **Setup:** the setup scripts parse, and `cloud-setup.sh` lists every folder in `skills/`.
- **Behaviour:** sample prompts run in fresh Claude sessions with this `CLAUDE.md`, and the script checks the replies. It uses the account's Claude usage.

Show me the output. If a behaviour check fails, read the saved reply before changing a rule. Replies vary, so run it again to see whether the failure repeats.

When you add or change a rule, add a prompt or a check for it in `verify.py`. Then run the script against the old rules and make sure the new check fails:

```bash
git show origin/main:CLAUDE.md > /tmp/old-rules.md
python3 .claude/skills/verify/verify.py /tmp/old-rules.md
```

The script covers only the to-do and problem-first rules. It passes the rules straight to Claude, so it doesn't test whether an installed copy loads. For that, run `/context` in a new session.
