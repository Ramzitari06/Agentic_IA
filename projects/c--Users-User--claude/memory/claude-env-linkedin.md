---
name: claude-env-linkedin
description: ~/.claude hosts the LinkedIn agent and the EHEC Master 1 revision agent with its own Python venv; Talend agents were archived 2026-12-29
metadata:
  type: project
---
~/.claude is set up as a git repo + VS Code workspace (claude.code-workspace) dedicated only to the LinkedIn agent (agents/linkedin-profile-coach.md). Inputs go in linkedin/entrees/, outputs in linkedin/sorties/.

Python: always use C:/Users/User/.claude/.venv/Scripts/python.exe (deps in requirements.txt: pypdf, python-docx), never the global Python.

On 2026-12-29 the user asked to clean up and keep only the LinkedIn project: talend-doc-word and talend-doc-confluence agents were moved to backups/archive-talend-2026-12-29/ (not deleted).

**Why:** user wants isolated libraries and a focused environment.
**How to apply:** don't recreate Talend tooling unless asked; restore from the archive if the user wants it back.

On 2026-12-29 the user also asked for a revision agent for EHEC Koléa (Alger) Master 1 exams: agents/revision-master1-ehec.md, courses in revision/cours/<matière>/ (not versioned), fiches in revision/fiches/, text extraction via tools/extract_text.py (venv, + python-pptx).

2026-12-29 decisions for the EHEC revision agent: deliverables are PDFs (md → tools/md_to_docx.py → tools/docx_to_pdf.ps1). Delivery is automatic, no re-confirmation: email the PDFs from ramzi.tari.pro@gmail.com (the connected Gmail) to hexmohamed25@gmail.com, then delete only the processed source files in revision/cours/ and revision/td/, and only if the send succeeded. The user chose this over archiving. Fiches .md are kept as the course reference. Gmail can't attach files from ~/.claude, so the PDFs are copied to the scratchpad first.
