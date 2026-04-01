# AI Screenshot Skill

A small cross-assistant setup for teams that want macOS screenshots saved to one predictable folder and then quickly reviewed in either Claude Code or Codex.

## What this repo includes

- `codex-screenshot-review/`: an installable Codex skill
- `claude-commands/`: `/ss` and `/screenshots` command aliases for Claude Code
- `codex-screenshot-review/scripts/setup-macos-screenshots.sh`: a one-time macOS setup script

## How it works

There are two moving parts:

1. macOS is configured to save screenshots into `~/Documents/Screenshots`
2. Your assistant looks in that folder for the newest screenshot files

That means everyone on the team can share the same screenshot convention, even if some people use Claude Code and others use Codex.

## Quick Start

### 1. Configure macOS screenshot storage

Run:

```bash
bash codex-screenshot-review/scripts/setup-macos-screenshots.sh
```

By default this creates and uses `~/Documents/Screenshots`.

If you want a different folder:

```bash
bash codex-screenshot-review/scripts/setup-macos-screenshots.sh ~/Some/Other/Folder
```

If you change the folder, keep the Claude and Codex paths aligned by updating:

- `claude-commands/ss.md`
- `claude-commands/screenshots.md`
- `codex-screenshot-review/SKILL.md`

### 2. Install in Codex

Point Codex at this skill path:

`https://github.com/0xTrey/ai-screenshot-skill/tree/main/codex-screenshot-review`

If you want the explicit installer command, Codex can run:

```bash
~/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py \
  --url https://github.com/0xTrey/ai-screenshot-skill/tree/main/codex-screenshot-review
```

Then restart Codex.

### 3. Install in Claude Code

Copy the command files into Claude's commands directory:

```bash
mkdir -p ~/.claude/commands
cp claude-commands/*.md ~/.claude/commands/
```

Then restart Claude Code.

## Usage

### Claude Code

- `/ss`
- `/ss 3`
- `/screenshots 3`

### Codex

Ask for things like:

- `Review my latest screenshot`
- `Look at the last 3 screenshots in my screenshots folder`
- `Analyze the newest screenshot for UI issues`

## Notes

- The screenshot-folder automation is just macOS screenshot-location configuration. There are no secrets, API keys, or env files required.
- Claude Code can use the command aliases directly against the shared folder.
- Codex environments vary. If a Codex environment cannot directly inspect a local image discovered from the folder, attach the screenshot or provide its full file path after the skill lists the newest file.
