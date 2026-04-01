---
description: Review recent screenshots for design feedback, code review, debugging, or visual context
arguments:
  - name: count
    description: Number of recent screenshots to review (default: 1)
    required: false
---

Review the $ARGUMENTS (default: 1) most recent screenshots from ~/Documents/Screenshots/.

Steps:
1. List screenshots sorted by newest first using Bash: `ls -t ~/Documents/Screenshots/*.png 2>/dev/null | head -n {count}`
2. Also check for other formats: `ls -t ~/Documents/Screenshots/*.{jpg,jpeg,PNG,JPG,JPEG} 2>/dev/null | head -n {count}`
3. Use the Read tool on each image file to view its contents
4. Analyze and respond based on what the user likely needs:
   - If it looks like code: review the code, spot issues, suggest fixes
   - If it looks like a design or UI: give design feedback and note UX issues
   - If it looks like an error or bug: help debug
   - If it's tweets, docs, or social content: summarize themes and insights
   - Otherwise: describe what you see and ask how you can help

Be concise. Focus on what is actionable or directly relevant.

If no screenshots are found, say so and confirm the folder exists.
