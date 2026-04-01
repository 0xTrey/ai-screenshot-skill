---
name: codex-screenshot-review
description: Review recent macOS screenshots from ~/Documents/Screenshots for debugging, code review, design feedback, or visual context. Use when the user asks to inspect their latest screenshot, recent screenshots, or screenshots saved in their screenshots folder.
---

# Codex Screenshot Review

Use this skill when the user wants help with screenshots that are normally saved into `~/Documents/Screenshots`.

## Default folder

The default folder is:

`~/Documents/Screenshots`

If the user has chosen a different folder, use that folder instead.

## Workflow

1. Determine how many screenshots the user wants reviewed. Default to `1`.
2. List the newest screenshot files first with shell commands such as:
   - `ls -t ~/Documents/Screenshots/*.png 2>/dev/null | head -n {count}`
   - `ls -t ~/Documents/Screenshots/*.{jpg,jpeg,PNG,JPG,JPEG} 2>/dev/null | head -n {count}`
3. If the user attached a screenshot or provided a full local file path, inspect that image directly with the available image tooling.
4. If the user asked for the latest screenshot from the folder and the environment can inspect a discovered local image path directly, inspect it.
5. If direct local image inspection is not available in the current environment, return the newest screenshot path and ask the user to attach the image or provide the full path explicitly.
6. Respond based on the likely need:
   - Code screenshot: review the code and point out concrete issues
   - Error screenshot: explain the failure and likely fix
   - UI or design screenshot: give focused design and UX feedback
   - Social or document screenshot: summarize what it shows
   - Other screenshot: describe what is visible and ask the next useful question

Be concise. Prefer actionable feedback over general commentary.

## Missing setup

If the screenshots folder does not exist or is empty, suggest running:

`bash codex-screenshot-review/scripts/setup-macos-screenshots.sh`
