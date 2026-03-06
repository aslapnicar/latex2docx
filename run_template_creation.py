"""Utility script to generate Word templates from rule files.

This script looks for YAML rule files under ``data/templates`` and uses the
``template_creator.create_template`` function to produce `.docx` templates in
the ``dist`` directory.  Each rule file named ``foo.yaml`` produces
``dist/foo.docx``.

The purpose is to provide a simple, text-based way of specifying the styles
that should appear in a Word template.
"""

from __future__ import annotations

from pathlib import Path

from template_creator import create_template


def main(base: Path | None = None) -> None:
    """Generate all templates found under the ``data/templates`` directory.

    Parameters
    ----------
    base : Path | None
        Root of the project.  Used by tests to override the location; if
        ``None`` the directory containing this file's parent is used.
    """
    # ``base`` makes testing easier; when not provided, use script location.
    if base is None:
        base = Path(__file__).parent
    rules_dir = base / "data" / "templates"
    output_dir = base / "dist" / "templates"
    output_dir.mkdir(exist_ok=True)

    for rules_file in rules_dir.glob("*.yaml"):
        name = rules_file.stem
        out_file = output_dir / f"{name}-template.docx"
        print(f"creating template from {rules_file} -> {out_file}")
        create_template(rules_file, out_file)


if __name__ == "__main__":
    main()
