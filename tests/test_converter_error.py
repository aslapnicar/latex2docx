"""Additional tests for error handling in ``convert``."""

import subprocess
import pytest

from latex2docx import converter


def test_convert_nonexistent_source(tmp_path):
    # missing input should raise FileNotFoundError
    with pytest.raises(FileNotFoundError):
        converter.convert(tmp_path / "nope.tex", tmp_path / "out.docx")


def test_convert_pandoc_failure(monkeypatch, tmp_path):
    # simulate pandoc returning non-zero exit status
    def fake_run(cmd, check, capture_output, text):
        raise subprocess.CalledProcessError(
            returncode=1,
            cmd=cmd,
            output="",
            stderr="something bad happened",
        )

    monkeypatch.setattr(subprocess, "run", fake_run)

    src = tmp_path / "in.tex"
    src.write_text("hello")
    out = tmp_path / "out.docx"

    with pytest.raises(RuntimeError) as excinfo:
        converter.convert(src, out)
    assert "pandoc command failed" in str(excinfo.value)
    assert "something bad happened" in str(excinfo.value)
