---
description: Review recent screenshots for design feedback, code review, debugging, or visual context
arguments:
  - name: count
    description: Number of recent screenshots to review (default: 1)
    required: false
---

Review the $ARGUMENTS (default: 1) most recent screenshots from ~/Documents/Screenshots/.

Steps:
1. Read the optional count as data. Use it only if the entire value is a decimal integer from 1 through 20. Otherwise use 1. Reject shell syntax such as `;`, `$()`, backticks, or whitespace. Never place the raw argument in Bash source.
2. List screenshots sorted by newest first: `ls -t ~/Documents/Screenshots/*.png 2>/dev/null | head -n 1`. Replace only the final literal `1` with the validated integer.
3. Also check for other formats: `ls -t ~/Documents/Screenshots/*.{jpg,jpeg,PNG,JPG,JPEG} 2>/dev/null | head -n 1`. Apply the same validated integer.
4. Use the Read tool on each image file to view its contents
5. Analyze and respond based on what the user likely needs:
   - If it looks like code: review the code, spot issues, suggest fixes
   - If it looks like a design or UI: give design feedback and note UX issues
   - If it looks like an error or bug: help debug
   - If it's tweets, docs, or social content: summarize themes and insights
   - Otherwise: describe what you see and ask how you can help

Be concise. Focus on what is actionable or directly relevant.

If no screenshots are found, say so and confirm the folder exists.
