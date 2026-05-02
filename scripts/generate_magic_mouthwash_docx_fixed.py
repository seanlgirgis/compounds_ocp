from pathlib import Path
import re
from docx import Document
from docx.shared import Inches
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT

ROOT = Path(r"D:\Workarea\compounds_ocp")
INPUT_MD = ROOT / r"compounds\magic_mouthwash_kgh\draft\risk_assessment_draft.md"
OUTPUT_DOCX = ROOT / r"outputs\magic_mouthwash_kgh_risk_assessment_draft.docx"
LOGO_PATH = ROOT / r"pharmacy_profile\logo\wallaces_logo.png"


def parse_table(lines, start_idx):
    header = [c.strip() for c in lines[start_idx].strip().strip("|").split("|")]
    rows = []
    idx = start_idx + 2
    while idx < len(lines):
        line = lines[idx].rstrip("\n")
        if not line.strip().startswith("|"):
            break
        row = [c.strip() for c in line.strip().strip("|").split("|")]
        rows.append(row)
        idx += 1
    return header, rows, idx


def is_table_divider(line):
    text = line.strip()
    if not (text.startswith("|") and text.endswith("|")):
        return False
    cells = [c.strip() for c in text.strip("|").split("|")]
    if not cells:
        return False
    return all(re.fullmatch(r":?-{3,}:?", cell) for cell in cells)


def add_inline_markdown(paragraph, text):
    parts = re.split(r"(\*\*.*?\*\*)", text)
    for part in parts:
        if not part:
            continue
        if part.startswith("**") and part.endswith("**") and len(part) >= 4:
            run = paragraph.add_run(part[2:-2])
            run.bold = True
        else:
            paragraph.add_run(part)


def normalize_metadata_line(line):
    return line.replace("*", "").strip().lower()


def add_markdown_content(doc, md_text):
    lines = md_text.splitlines()
    i = 0
    skipped_h1 = False
    skipping_opening_metadata = True
    metadata_labels = (
        "compound:",
        "pharmacy:",
        "location:",
        "status:",
        "source sample:",
    )

    while i < len(lines):
        raw = lines[i]
        line = raw.strip()

        # Skip blank lines and separators before the real body begins.
        if skipping_opening_metadata and (not line or line == "---"):
            i += 1
            continue

        # Skip the first Markdown H1. The cover page already provides the title.
        if line.startswith("#"):
            level = len(line) - len(line.lstrip("#"))
            text = line[level:].strip()
            if level == 1 and not skipped_h1:
                skipped_h1 = True
                i += 1
                continue

        # After the skipped H1, remove the opening metadata block from the body.
        # The cover page already contains these fields.
        if skipping_opening_metadata:
            normalized = normalize_metadata_line(line)
            if any(normalized.startswith(label) for label in metadata_labels):
                i += 1
                continue

            # Once we reach the first real section, stop metadata skipping.
            if line.startswith("## ") or re.match(r"^\d+\.\s+", line):
                skipping_opening_metadata = False
            elif skipped_h1:
                # Defensive fallback: if a non-metadata content line appears after H1,
                # start rendering from here instead of skipping too much.
                skipping_opening_metadata = False

        if not line:
            i += 1
            continue

        if line == "---":
            doc.add_paragraph()
            i += 1
            continue

        if line.startswith("#"):
            level = len(line) - len(line.lstrip("#"))
            text = line[level:].strip()
            if level <= 2:
                doc.add_heading(text, level=level)
            else:
                doc.add_heading(text, level=2)
            i += 1
            continue

        if line.startswith("- "):
            bullet = doc.add_paragraph(style="List Bullet")
            add_inline_markdown(bullet, line[2:].strip())
            i += 1
            continue

        if line.startswith("|") and (i + 1) < len(lines) and is_table_divider(lines[i + 1]):
            header, rows, next_i = parse_table(lines, i)
            col_count = max(len(header), max((len(r) for r in rows), default=0))
            table = doc.add_table(rows=1, cols=col_count)
            table.style = "Table Grid"

            for col in range(col_count):
                table.rows[0].cells[col].text = header[col] if col < len(header) else ""

            for r in rows:
                row_cells = table.add_row().cells
                for col in range(col_count):
                    row_cells[col].text = r[col] if col < len(r) else ""

            i = next_i
            continue

        para = doc.add_paragraph()
        add_inline_markdown(para, raw)
        i += 1


def main():
    if not INPUT_MD.exists():
        raise FileNotFoundError(f"Input markdown not found: {INPUT_MD}")

    md_text = INPUT_MD.read_text(encoding="utf-8")
    doc = Document()

    if LOGO_PATH.exists():
        logo_para = doc.add_paragraph()
        logo_para.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
        logo_run = logo_para.add_run()
        logo_run.add_picture(str(LOGO_PATH), width=Inches(2.5))

    main_title = doc.add_heading("Magic Mouthwash KGH", level=0)
    main_title.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER

    subtitle = doc.add_paragraph("Non-Sterile Compounding Risk Assessment Draft")
    subtitle.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER

    doc.add_paragraph()
    cover_fields = [
        "Pharmacy: Wallaces Drug Store",
        "Location: Napanee",
        "Status: Draft for pharmacist review",
        "Source sample: Non.docx",
    ]
    for field in cover_fields:
        p = doc.add_paragraph(field)
        p.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER

    doc.add_page_break()

    add_markdown_content(doc, md_text)

    section = doc.sections[0]
    footer = section.footer
    footer.paragraphs[0].text = "Draft for pharmacist review only"

    OUTPUT_DOCX.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(OUTPUT_DOCX))
    print(str(OUTPUT_DOCX))


if __name__ == "__main__":
    main()
