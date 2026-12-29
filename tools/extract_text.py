"""Extrait le texte de supports de cours pour l'agent de révision.

Usage : python extract_text.py <fichier_ou_dossier> [...]
Formats : .pdf, .docx, .pptx, .txt, .md
Sortie (stdout, UTF-8) : texte avec repères [Page N] / [Diapo N] pour citer les sources.
"""
import sys
from pathlib import Path

SUPPORTED = {".pdf", ".docx", ".pptx", ".txt", ".md"}


def extract_pdf(path: Path) -> str:
    from pypdf import PdfReader
    out, empty = [], 0
    for i, page in enumerate(PdfReader(str(path)).pages, 1):
        text = (page.extract_text() or "").strip()
        if not text:
            empty += 1
        out.append(f"[Page {i}]\n{text}")
    if out and empty == len(out):
        out.append("[AVERTISSEMENT] Aucun texte extrait : PDF probablement scanné (image). "
                   "Lire les pages comme images ou demander une version texte.")
    return "\n\n".join(out)


def extract_docx(path: Path) -> str:
    from docx import Document
    doc = Document(str(path))
    parts = []
    for p in doc.paragraphs:
        if not p.text.strip():
            continue
        style = (p.style.name or "").lower()
        prefix = "## " if style.startswith(("heading", "titre")) else ""
        parts.append(prefix + p.text.strip())
    for t_i, table in enumerate(doc.tables, 1):
        parts.append(f"[Tableau {t_i}]")
        for row in table.rows:
            parts.append(" | ".join(c.text.strip() for c in row.cells))
    return "\n".join(parts)


def extract_pptx(path: Path) -> str:
    from pptx import Presentation
    out = []
    for i, slide in enumerate(Presentation(str(path)).slides, 1):
        texts = [sh.text_frame.text.strip() for sh in slide.shapes
                 if sh.has_text_frame and sh.text_frame.text.strip()]
        if slide.has_notes_slide and slide.notes_slide.notes_text_frame.text.strip():
            texts.append("Notes : " + slide.notes_slide.notes_text_frame.text.strip())
        out.append(f"[Diapo {i}]\n" + "\n".join(texts))
    return "\n\n".join(out)


def extract(path: Path) -> str:
    ext = path.suffix.lower()
    if ext == ".pdf":
        return extract_pdf(path)
    if ext == ".docx":
        return extract_docx(path)
    if ext == ".pptx":
        return extract_pptx(path)
    return path.read_text(encoding="utf-8", errors="replace")


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    files = []
    for arg in sys.argv[1:]:
        p = Path(arg)
        files += sorted(f for f in p.rglob("*") if f.suffix.lower() in SUPPORTED) if p.is_dir() else [p]
    for f in files:
        print(f"\n===== FICHIER : {f.name} =====")
        try:
            print(extract(f))
        except Exception as e:  # on continue sur les autres fichiers
            print(f"[ERREUR] {f.name} : {e}")


if __name__ == "__main__":
    main()
