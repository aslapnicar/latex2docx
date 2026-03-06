# latex2docx

## LaTeX to DOCX Converter with Template Support

A Python tool for converting LaTeX documents to Microsoft Word (.docx) format using [Pandoc](https://pandoc.org/), with support for custom Word templates and style extraction.

## Features

- **LaTeX to DOCX Conversion**: Convert `.tex` files to `.docx` using Pandoc.
- **Custom Templates**: Apply Word document templates for consistent styling.
- **Template Creation**: Generate DOCX templates from YAML style definitions.
- **Style Extraction**: Extract and list paragraph styles from existing DOCX files.
- **CLI and Python API**: Use via command-line or programmatically.

## Installation

1. **Install Pandoc**:
   - Download from [pandoc.org](https://pandoc.org/installing.html) or install via package manager (e.g., `brew install pandoc` on macOS, `apt install pandoc` on Ubuntu).
   - Alternatively, install the Python package: `pip install pandoc`.

2. **Install the Project**:
   ```sh
   git clone https://github.com/aslapnicar/latex2docx.git
   cd latex2docx
   python -m venv .venv
   source .venv/bin/activate  # Windows: .venv\Scripts\activate
   pip install -e .
   ```

   Or install directly:
   ```sh
   pip install git+https://github.com/aslapnicar/latex2docx.git
   ```

## Usage

### Command-Line Interface

Convert a LaTeX file to DOCX:
```sh
python -m latex2docx input.tex output.docx
```

With a reference template:
```sh
python -m latex2docx input.tex output.docx --reference-doc template.docx
```

Additional Pandoc options:
```sh
python -m latex2docx input.tex output.docx --pandoc-args --toc --standalone
```

### Python API

```python
from latex2docx import convert

convert("input.tex", "output.docx", reference_doc="template.docx")
```

### Included Scripts

- **Convert LaTeX**: Run `python run_convertion.py` to convert the example LaTeX file.
- **Create Templates**: Run `python run_template_creation.py` to generate DOCX templates from YAML rules in `data/templates/`.
- **Extract Styles**: Run `python extract_docx_styles.py` to list styles in a DOCX file.

### Template Creation

Define styles in YAML (e.g., `data/templates/example.yaml`):
```yaml
Normal:
  font: Arial
  size: 12
Title:
  font: Arial
  size: 18
  bold: true
```

Generate the template:
```sh
python run_template_creation.py
```

## Project Structure

- `latex2docx/`: Core conversion package.
- `template_creator/`: Template generation tools.
- `data/`: Example LaTeX files and YAML templates.
- `tests/`: Unit tests.
- `extract_docx_styles.py`: Standalone style extractor.

## Contributing

1. Fork the repository.
2. Create a feature branch.
3. Add tests and ensure they pass.
4. Submit a pull request.

## License

MIT License (add license file if needed).

```python
from latex2docx import convert
convert('in.tex', 'out.docx', reference_doc='mytemplate.docx')
```

If you do not provide a reference document, pandoc will generate a default
Word style that you can customize later in Word.

### Generating templates from YAML rules

The companion `template_creator` CLI can build a .docx (or .dotx) file from a
simple YAML configuration describing paragraph and character styles.  The
utility looks for YAML files under `data/templates` and writes the output to
`dist`:

```sh
create-template [--extension {.docx,.dotx}]
```

Each generated file may then be supplied to `latex2docx` as the reference
document.  Use the `.dotx` extension if you want Word to treat the output as a
true template; pandoc itself is happy with either format.

```python
from latex2docx import convert
convert('in.tex', 'out.docx', reference_doc='mytemplate.docx')
```

If you do not provide a reference document, pandoc will generate a default
Word style that you can customize later in Word.

You can also import the `convert` function in Python:

```python
from latex2docx import convert
convert('paper.tex', 'paper.docx')
```

## Development

Run the test suite with:

```sh
pytest
```

Lint the code with `pylint` or `black` using the provided configuration in
`pyproject.toml`.

## Data

The `data` directory contains an Elsevier article template that you can use
for experimentation. It is not required by the converter.
