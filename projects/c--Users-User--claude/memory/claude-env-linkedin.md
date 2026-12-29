---
name: claude-env-linkedin
description: ~/.claude is organised as a single LinkedIn project with its own Python venv; Talend agents were archived 2026-12-29
metadata:
  type: project
---
~/.claude is set up as a git repo + VS Code workspace (claude.code-workspace) dedicated only to the LinkedIn agent (agents/linkedin-profile-coach.md). Inputs go in linkedin/entrees/, outputs in linkedin/sorties/.

Python: always use C:/Users/User/.claude/.venv/Scripts/python.exe (deps in requirements.txt: pypdf, python-docx), never the global Python.

On 2026-12-29 the user asked to clean up and keep only the LinkedIn project: talend-doc-word and talend-doc-confluence agents were moved to backups/archive-talend-2026-12-29/ (not deleted).

**Why:** user wants isolated libraries and a focused environment.
**How to apply:** don't recreate Talend tooling unless asked; restore from the archive if the user wants it back.
