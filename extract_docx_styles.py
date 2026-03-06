"""Script to read a DOCX file and print all paragraph styles used."""

import sys
from pathlib import Path
from docx import Document


def main(docx_path: str | Path) -> None:
    """Read DOCX file and print unique paragraph styles."""
    doc_path = Path(docx_path)
    if not doc_path.exists():
        print(f"File not found: {doc_path}")
        return

    doc = Document(str(doc_path))
    styles = set()
    for para in doc.paragraphs:
        if para.style:
            styles.add(para.style.name)

    print("Paragraph styles used:")
    for style in sorted(styles):
        print(f"- {style}")


if __name__ == "__main__":
    docx_path: str | Path
    if len(sys.argv) == 2:
        docx_path = sys.argv[1]
    else:
        base = Path(__file__).parent
        input_file_name = "elsarticle-example.docx"
        docx_path = base / "dist" / "documents" / input_file_name
    main(docx_path)
