"""Tests for the latex2docx.converter module."""

import subprocess
import pytest

from latex2docx import converter


def test_missing_source(tmp_path):
    out_file = tmp_path / "out.docx"
    with pytest.raises(FileNotFoundError):
        converter.convert("nonexistent.tex", out_file)


def test_pandoc_invocation(monkeypatch, tmp_path):
    # ensure our command is invoked correctly without running pandoc
    # keep a record of every invocation
    called = {'cmds': []}

    def fake_run(cmd, check):
        called['cmds'].append((cmd, check))

    monkeypatch.setattr(subprocess, 'run', fake_run)

    src = tmp_path / "input.tex"
    src.write_text("Hello")
    out = tmp_path / "output.docx"

    # first invocation with extra args
    converter.convert(src, out, pandoc_args=["--standalone"])
    # second invocation using defaults
    converter.convert(src, out)

    # verify the first call included our extra argument
    first_cmd, first_check = called['cmds'][0]
    assert first_check is True
    assert first_cmd[0] == 'pandoc'
    assert str(src) in first_cmd
    assert '-o' in first_cmd
    assert str(out) in first_cmd
    assert '--standalone' in first_cmd


def test_reference_doc(monkeypatch, tmp_path):
    called = {}

    def fake_run(cmd, check):
        called['cmd'] = cmd
        called['check'] = check

    monkeypatch.setattr(subprocess, 'run', fake_run)

    src = tmp_path / "input.tex"
    src.write_text("Hello")
    out = tmp_path / "output.docx"
    ref = tmp_path / "template.docx"
    ref.write_text("fake")

    converter.convert(src, out, reference_doc=ref)

    assert '--reference-doc' in called['cmd']
    assert str(ref) in called['cmd']
