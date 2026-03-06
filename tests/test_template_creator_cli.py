"""Tests for the ``template_creator`` command line script."""

import shutil
import yaml  # type: ignore
from docx import Document

from template_creator import cli


def test_template_creator_cli_runs(tmp_path):
    # create a simple rules file
    base = tmp_path
    templates_dir = base / "data" / "templates"
    templates_dir.mkdir(parents=True)
    rules = {"Normal": {"font": "Arial", "size": 10}}
    rules_file = templates_dir / "alpha.yaml"
    rules_file.write_text(yaml.dump(rules))

    dist = base / "dist"
    if dist.exists():
        shutil.rmtree(dist)

    # run without specifying extension (defaults to .docx)
    cli.main(base, extension=".docx")
    out_file = dist / "alpha.docx"
    assert out_file.exists()

    doc = Document(str(out_file))
    font_name = doc.styles["Normal"].font.name  # type: ignore[attr-defined]
    assert font_name == "Arial"


def test_template_creator_cli_dotx(tmp_path):
    base = tmp_path
    templates_dir = base / "data" / "templates"
    templates_dir.mkdir(parents=True)
    rules = {"Normal": {"font": "Times New Roman", "size": 12}}
    rules_file = templates_dir / "beta.yaml"
    rules_file.write_text(yaml.dump(rules))

    dist = base / "dist"
    if dist.exists():
        shutil.rmtree(dist)

    cli.main(base, extension=".dotx")
    out_file = dist / "beta.dotx"
    assert out_file.exists()

    doc = Document(str(out_file))
    font_name = doc.styles["Normal"].font.name  # type: ignore[attr-defined]
    assert font_name == "Times New Roman"
