# Environnement Claude Code — agents LinkedIn & révision EHEC

| Élément | Rôle |
|---|---|
| `CLAUDE.md` | Instructions globales chargées à chaque session |
| `agents/linkedin-profile-coach.md` | Agent coach de profil LinkedIn |
| `agents/revision-master1-ehec.md` | Agent de révision Master 1 EHEC (fiches, QCM, planning) |
| `revision/cours/<matière>/` | Supports de cours déposés (PDF, Word, PowerPoint) — non versionnés |
| `revision/td/<matière>/` | TD et exercices sans correction (non versionnés) |
| `revision/corriges/<matière>/` | Corrigés détaillés générés (.md, .docx, .pdf) |
| `revision/fiches/<matière>/` | Fiches de révision générées (.md source, .docx modifiable, **.pdf à lire**) |
| `tools/extract_text.py` | Extraction du texte des cours (repères Page/Diapo) |
| `tools/md_to_docx.py` | Conversion des fiches Markdown en Word (.docx) |
| `tools/docx_to_pdf.ps1` | Conversion Word → PDF via Microsoft Word |
| `linkedin/entrees/` | Profil collé, export PDF LinkedIn, CV, offres d'emploi |
| `linkedin/sorties/` | Propositions générées (titre, À propos, expériences…) |
| `.venv/` | Environnement Python isolé (non versionné) |
| `requirements.txt` | Dépendances : `pypdf`, `python-docx`, `python-pptx` |
| `projects/*/memory/` | Mémoire persistante de Claude |

Recréer le venv :
```powershell
python -m venv C:\Users\User\.claude\.venv
C:\Users\User\.claude\.venv\Scripts\python.exe -m pip install -r C:\Users\User\.claude\requirements.txt
```

Archive des anciens agents Talend : `backups/archive-talend-2026-12-29/` (non versionnée).
