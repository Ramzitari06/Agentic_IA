# Instructions globales Claude Code

## Profil
- Data Engineer (Talend, SQL, Cloud, pipelines). Langue de travail : français.

## Projet actif : LinkedIn
- Agent : `agents/linkedin-profile-coach.md`.
- Déposer profil / export PDF / CV / offres dans `~/.claude/linkedin/entrees/`.
- Écrire les résultats (Markdown) dans `~/.claude/linkedin/sorties/`.

## Environnement Python
- Toujours utiliser le venv du projet, jamais le Python global :
  `C:/Users/User/.claude/.venv/Scripts/python.exe`
- Dépendances listées dans `~/.claude/requirements.txt` ; installer avec
  `C:/Users/User/.claude/.venv/Scripts/python.exe -m pip install -r C:/Users/User/.claude/requirements.txt`.
