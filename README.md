# prompts

My standing instructions for Claude Code, kept in one place. Each machine loads them at user level, so project repos need no changes.

- `CLAUDE.md`: how I want Claude to work, in every project
- `skills/`: skills I use in every project

This repo is public. Keep secrets and employer information out of it.

## Laptop

```bash
git clone https://github.com/gastonrieder/prompts.git ~/prompts
bash ~/prompts/install.sh
```

To update, run `git pull` in `~/prompts`. Run `install.sh` again after adding a skill.

## Cloud sessions

Paste this into the environment's **Setup script** at claude.ai/code:

```bash
#!/bin/bash
curl -fsSL https://raw.githubusercontent.com/gastonrieder/prompts/main/cloud-setup.sh | bash || true
```

The setup result is cached for about two days, so changes can take that long to arrive. Editing the setup script refreshes it. After adding a skill, add its name to `SKILLS` in `cloud-setup.sh`.

Run `/context` in a new session to check that the rules loaded.

## What belongs in each project instead

Build and test commands, `verify` skills, and product, design or security docs.

## Credits

`skills/plain-writing` is copied from [docwriter-org/plain-writing-skill](https://github.com/docwriter-org/plain-writing-skill) under the MIT License.

`skills/founding-designer` is copied from [rjmahesh/founding-designer](https://github.com/rjmahesh/founding-designer) under the MIT License. I changed its description so that it only covers visual design.
