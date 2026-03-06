"""Tests for the latex2docx command line script."""

from latex2docx import cli


def test_cli_missing_input(tmp_path, capsys):
    # run with a non-existent file and check exit code and output
    exit_code = cli.main(
        [str(tmp_path / "nope.tex"), str(tmp_path / "out.docx")]
    )
    assert exit_code == 1
    captured = capsys.readouterr()
    assert "input file does not exist" in captured.err


def test_cli_calls_convert(monkeypatch):
    # verify that the CLI passes arguments through to converter.convert
    called = {}

    def fake_convert(src, dst, pandoc_args=None, reference_doc=None):
        called['src'] = src
        called['dst'] = dst
        called['args'] = pandoc_args
        called['ref'] = reference_doc

    monkeypatch.setattr(cli, 'convert', fake_convert)
    exit_code = cli.main(['a.tex', 'b.docx', '--pandoc-args', '--foo'])
    assert exit_code == 0
    assert called['src'] == 'a.tex'
    assert called['dst'] == 'b.docx'
    assert '--foo' in called['args']

    # verify reference-doc is forwarded
    exit_code = cli.main(['a.tex', 'b.docx', '--reference-doc', 'tmpl.docx'])
    assert exit_code == 0
    assert called['src'] == 'a.tex'
    assert called['dst'] == 'b.docx'
    assert called['args'] is None
    assert called['ref'] == 'tmpl.docx'
