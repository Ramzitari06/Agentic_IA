# Environnement Claude Code — projet LinkedIn

| Élément | Rôle |
|---|---|
| `CLAUDE.md` | Instructions globales chargées à chaque session |
| `agents/linkedin-profile-coach.md` | Agent coach de profil LinkedIn |
| `linkedin/entrees/` | Profil collé, export PDF LinkedIn, CV, offres d'emploi |
| `linkedin/sorties/` | Propositions générées (titre, À propos, expériences…) |
| `.venv/` | Environnement Python isolé (non versionné) |
| `requirements.txt` | Dépendances : `pypdf`, `python-docx` |
| `projects/*/memory/` | Mémoire persistante de Claude |

Recréer le venv :
```powershell
python -m venv C:\Users\User\.claude\.venv
C:\Users\User\.claude\.venv\Scripts\python.exe -m pip install -r C:\Users\User\.claude\requirements.txt
```

Archive des anciens agents Talend : `backups/archive-talend-2026-12-29/` (non versionnée).
