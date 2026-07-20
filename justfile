# Build the default root CV from cv.yml to Ed_Singleton_CV.*
build:
    uv run scripts/yaml-to-json.py cv.yml Ed_Singleton_CV.json
    uv run scripts/pug-to-html.py cv.yml Ed_Singleton_CV.html
    uv run scripts/html-to-pdf.py Ed_Singleton_CV.html Ed_Singleton_CV.pdf
    just docx Ed_Singleton_CV.html Ed_Singleton_CV.docx

# Build the default CV PDF inside the Docker image.
docker-pdf:
    UID=$$(id -u) GID=$$(id -g) docker compose run --rm pdf

# Build a DOCX from an already-built HTML file
docx input output:
    pandoc {{input}} --from html --to docx --output {{output}}

# Build one named CV version from versions/<version>.yml to dist/<version>/Ed_Singleton_CV.*
build-version version:
    uv run scripts/yaml-to-json.py versions/{{version}}.yml dist/{{version}}/Ed_Singleton_CV.json
    uv run scripts/pug-to-html.py versions/{{version}}.yml dist/{{version}}/Ed_Singleton_CV.html
    uv run scripts/html-to-pdf.py dist/{{version}}/Ed_Singleton_CV.html dist/{{version}}/Ed_Singleton_CV.pdf
    just docx dist/{{version}}/Ed_Singleton_CV.html dist/{{version}}/Ed_Singleton_CV.docx

# Build every maintained CV version
build-all:
    just build
    just build-version general
    just build-version government
    just build-version ai-technical-lead
