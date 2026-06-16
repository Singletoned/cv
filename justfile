# Build the default root CV from cv.yml to cv.json/cv.html/cv.pdf
build:
    uv run scripts/yaml-to-json.py cv.yml cv.json
    uv run scripts/pug-to-html.py cv.yml cv.html
    uv run scripts/html-to-pdf.py cv.html cv.pdf

# Build one named CV version from versions/<version>.yml to dist/<version>.*
build-version version:
    uv run scripts/yaml-to-json.py versions/{{version}}.yml dist/{{version}}.json
    uv run scripts/pug-to-html.py versions/{{version}}.yml dist/{{version}}.html
    uv run scripts/html-to-pdf.py dist/{{version}}.html dist/{{version}}.pdf

# Build every maintained CV version
build-all:
    just build
    just build-version general
    just build-version mod-technical-lead
