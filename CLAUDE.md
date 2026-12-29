# Instructions globales Claude Code

## Profil
- Data Engineer (Talend, SQL, Cloud, pipelines). Langue de travail : français.

## Projet : LinkedIn
- Agent : `agents/linkedin-profile-coach.md`.
- Déposer profil / export PDF / CV / offres dans `~/.claude/linkedin/entrees/`.
- Écrire les résultats (Markdown) dans `~/.claude/linkedin/sorties/`.

## Projet : révision Master 1 EHEC (Koléa)
- Agent : `agents/revision-master1-ehec.md`.
- Cours à déposer dans `~/.claude/revision/cours/<matière>/`, fiches produites dans `~/.claude/revision/fiches/<matière>/`.
- Extraction : `C:/Users/User/.claude/.venv/Scripts/python.exe C:/Users/User/.claude/tools/extract_text.py <chemin>`.
- TD sans correction à déposer dans `~/.claude/revision/td/<matière>/`. Corrigés détaillés produits dans `~/.claude/revision/corriges/<matière>/`.
- Les fiches et les corrigés sont toujours livrés **en PDF** (plus un .docx modifiable). Chaîne : `.md` → `tools/md_to_docx.py` (venv) → `.docx` → `tools/docx_to_pdf.ps1` (Word) → `.pdf`.
- Livraison **automatique**, décidée par l'utilisateur le 29/12/2026 : après chaque fiche ou corrigé, envoyer les PDF par mail depuis ramzi.tari.pro@gmail.com vers **hexmohamed25@gmail.com** (sauf autre adresse donnée dans la demande), sans redemander. Ensuite, seulement si l'envoi a réussi, supprimer les cours ou TD d'origine traités (`revision/cours/`, `revision/td/`). Les fiches et les corrigés sont toujours conservés.
- Gmail refuse les pièces jointes situées dans `~/.claude` : copier d'abord les PDF dans le scratchpad, puis les joindre depuis là.
- Ne pas toucher au dossier Téléchargements (`C:/Users/User/Downloads`) sauf demande explicite.

## Environnement Python
- Toujours utiliser le venv du projet, jamais le Python global :
  `C:/Users/User/.claude/.venv/Scripts/python.exe`
- Dépendances listées dans `~/.claude/requirements.txt` ; installer avec
  `C:/Users/User/.claude/.venv/Scripts/python.exe -m pip install -r C:/Users/User/.claude/requirements.txt`.
