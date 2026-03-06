"""Example script to convert the Overleaf LaTeX template to DOCX.

This script bypasses the CLI and directly invokes ``latex2docx.converter``. It
is intended for quick experimentation with the template located under
``data/Elsevier_Article__elsarticle__Template``.

The paths are defined as variables in the ``__main__`` section and the
document is written to the ``dist`` directory.
"""

from __future__ import annotations

from pathlib import Path

from latex2docx import converter


if __name__ == "__main__":
    # input and output paths -------------------------------------------------
    base = Path(__file__).parent
    input_file_name = Path("elsarticle-example.tex")
    input_file = base / "data" / "latex" / input_file_name
    output_dir = base / "dist" / "documents"
    output_dir.mkdir(exist_ok=True)
    output_file = output_dir / input_file_name.with_suffix('.docx')

    # optionally supply a reference template --------------------------------
    candidate_template_path = (
        base / "dist" / "templates" / "example-template.docx"
    )  # type: Path
    template_path: Path | None
    if candidate_template_path.exists():
        template_path = candidate_template_path
        print(f"using reference template {template_path}")
    else:
        template_path = None

    # run conversion ----------------------------------------------------------
    print(f"Converting {input_file} → {output_file}")
    converter.convert(input_file, output_file, reference_doc=template_path)
    print("done")
