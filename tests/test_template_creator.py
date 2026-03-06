"""Tests for the ``template_creator.cli`` command-line interface."""

import shutil
import yaml # type: ignore
from docx import Document

from template_creator.cli import main


def test_run_creates_templates(tmp_path):
    # set up a fake data/templates directory with one rules file
    base = tmp_path
    templates_dir = base / "data" / "templates"
    templates_dir.mkdir(parents=True)
    rules = {"Normal": {"font": "Arial", "size": 10}}
    rules_file = templates_dir / "alpha.yaml"
    rules_file.write_text(yaml.dump(rules))

    # run the utility using tmp_path as its base
    dist = base / "dist"
    if dist.exists():
        shutil.rmtree(dist)

    # default extension should still produce a .docx
    main(base)
    out_file = dist / "alpha.docx"
    assert out_file.exists()

    # verify content via python-docx
    doc = Document(str(out_file))
    # ``font`` isn't recognized by stubs; ignore in test as well
    font_name = doc.styles["Normal"].font.name  # type: ignore[attr-defined]
    assert font_name == "Arial"

    # now regenerate using the .dotx extension
    shutil.rmtree(dist)
    # pyright/mypy may not yet know about the ``extension`` keyword; silence
    # the warning here since the signature is correct.
    main(base, extension=".dotx")  # type: ignore[call-arg]
    out_file_dot = dist / "alpha.dotx"
    assert out_file_dot.exists()

    # document package is identical; python-docx can open it just fine
    doc2 = Document(str(out_file_dot))
    font_name2 = doc2.styles["Normal"].font.name  # type: ignore[attr-defined]
    assert font_name2 == "Arial"
