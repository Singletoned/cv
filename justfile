# Build CV from YAML to HTML to PDF
build:
    uv run scripts/yaml-to-json.py
    uv run scripts/pug-to-html.py
    uv run scripts/html-to-pdf.py
