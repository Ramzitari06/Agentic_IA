"""Convertit les fiches de révision Markdown en Word (.docx).

Usage : python md_to_docx.py <fichier.md ou dossier> [...]
Crée <nom>.docx à côté de chaque .md (écrase l'ancienne version).
Gère : titres #..####, paragraphes, listes - / 1., lignes de continuation
indentées, citations >, tableaux |, séparateurs ---, **gras**, *italique*, `code`.
"""
import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ACCENT = RGBColor(0x1F, 0x4E, 0x79)
INLINE = re.compile(r"(\*\*.+?\*\*|`[^`]+`|(?<![\w*])\*(?!\s).+?(?<!\s)\*(?![\w*]))")
TABLE_SEP = re.compile(r"^\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?\s*$")
ORDERED = re.compile(r"^(\d+)[.)]\s+(.*)")
BULLET = re.compile(r"^[-*+]\s+(.*)")


def add_inline(par, text, bold=False, italic=False):
    """Ajoute du texte en interprétant **gras**, *italique* et `code`."""
    for part in INLINE.split(text):
        if not part:
            continue
        if part.startswith("**") and part.endswith("**") and len(part) > 4:
            add_inline(par, part[2:-2], True, italic)
        elif part.startswith("`") and part.endswith("`"):
            run = par.add_run(part[1:-1])
            run.font.name = "Consolas"
            run.bold, run.italic = bold, italic
        elif part.startswith("*") and part.endswith("*") and len(part) > 2:
            add_inline(par, part[1:-1], bold, True)
        else:
            run = par.add_run(part)
            run.bold, run.italic = bold, italic


def shade(cell, hex_color):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_color)
    tc_pr.append(shd)


def split_row(line):
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    return [c.strip() for c in re.split(r"(?<!\\)\|", line)]


def add_table(doc, rows):
    header, body = rows[0], rows[1:]
    ncols = len(header)
    table = doc.add_table(rows=1, cols=ncols)
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, text in enumerate(header):
        cell = table.rows[0].cells[i]
        cell.paragraphs[0].text = ""
        add_inline(cell.paragraphs[0], text, bold=True)
        shade(cell, "D9E2F3")
    for row in body:
        cells = table.add_row().cells
        for i in range(ncols):
            cells[i].paragraphs[0].text = ""
            add_inline(cells[i].paragraphs[0], row[i] if i < len(row) else "")
    for row in table.rows:
        for cell in row.cells:
            for p in cell.paragraphs:
                p.paragraph_format.space_after = Pt(2)
                for r in p.runs:
                    r.font.size = Pt(9.5)
    doc.add_paragraph()


def set_styles(doc):
    sec = doc.sections[0]
    sec.left_margin = sec.right_margin = Cm(2)
    sec.top_margin = sec.bottom_margin = Cm(1.8)
    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(11)
    normal.paragraph_format.space_after = Pt(4)
    for lvl, size in ((1, 18), (2, 14), (3, 12), (4, 11)):
        st = doc.styles[f"Heading {lvl}"]
        st.font.name = "Calibri"
        st.font.size = Pt(size)
        st.font.color.rgb = ACCENT
        st.paragraph_format.space_before = Pt(12 if lvl > 1 else 0)
        st.paragraph_format.space_after = Pt(4)


def convert(md_path: Path) -> Path:
    lines = md_path.read_text(encoding="utf-8").splitlines()
    doc = Document()
    set_styles(doc)
    last_par = None  # pour rattacher les lignes de continuation indentées
    i = 0
    while i < len(lines):
        raw = lines[i]
        line = raw.strip()

        if not line:
            last_par = None
            i += 1
            continue

        # Tableau : ligne | suivie d'un séparateur |---|
        if line.startswith("|") and i + 1 < len(lines) and TABLE_SEP.match(lines[i + 1].strip()):
            rows = [split_row(line)]
            i += 2
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(split_row(lines[i]))
                i += 1
            add_table(doc, rows)
            last_par = None
            continue

        m = re.match(r"^(#{1,6})\s+(.*)", line)
        if m:
            level = min(len(m.group(1)), 4)
            par = doc.add_heading("", level=level)
            add_inline(par, m.group(2))
            last_par = None
        elif re.fullmatch(r"-{3,}|\*{3,}|_{3,}", line):
            doc.add_paragraph("─" * 40).alignment = 1
            last_par = None
        elif line.startswith(">"):
            par = doc.add_paragraph(style="Intense Quote")
            add_inline(par, line.lstrip(">").strip())
            last_par = par
        elif raw[:1] in (" ", "\t") and last_par is not None:
            # continuation d'un élément de liste : nouveau paragraphe indenté
            par = doc.add_paragraph()
            par.paragraph_format.left_indent = Cm(1.2)
            add_inline(par, line)
            last_par = par
        elif ORDERED.match(line):
            num, text = ORDERED.match(line).groups()
            par = doc.add_paragraph()
            par.paragraph_format.left_indent = Cm(0.8)
            par.paragraph_format.first_line_indent = Cm(-0.6)
            par.add_run(f"{num}. ").bold = True
            add_inline(par, text)
            last_par = par
        elif BULLET.match(line):
            par = doc.add_paragraph(style="List Bullet")
            add_inline(par, BULLET.match(line).group(1))
            last_par = par
        else:
            par = doc.add_paragraph()
            add_inline(par, line)
            last_par = par
        i += 1

    out = md_path.with_suffix(".docx")
    doc.save(str(out))
    return out


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for arg in sys.argv[1:]:
        p = Path(arg)
        targets = sorted(p.glob("*.md")) if p.is_dir() else [p]
        for md in targets:
            print(f"OK  {convert(md)}")


if __name__ == "__main__":
    main()
