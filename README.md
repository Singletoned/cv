Latest default version of my CV is available here:

	PDF: https://github.com/Singletoned/cv/blob/main/Ed_Singleton_CV.pdf
	HTML: https://github.com/Singletoned/cv/blob/main/Ed_Singleton_CV.html

## Versions

Maintained CV source variants live in `versions/`:

- `general.yml` for general software developer and data engineer roles.
- `government.yml` for general UK government digital and data roles.
- `ai-technical-lead.yml` for AI technical lead roles.

Build the default root CV as `Ed_Singleton_CV.json`, `Ed_Singleton_CV.html`, `Ed_Singleton_CV.pdf`, and `Ed_Singleton_CV.docx`:

```sh
just build
```

To build the default PDF without installing WeasyPrint and its system dependencies locally, use Docker:

```sh
just docker-pdf
```

This builds the `pdf` Compose image when needed and writes `Ed_Singleton_CV.json`, `Ed_Singleton_CV.html`, and `Ed_Singleton_CV.pdf` to the repository root.

Build a specific variant into `dist/<version>/` as `Ed_Singleton_CV.json`, `Ed_Singleton_CV.html`, `Ed_Singleton_CV.pdf`, and `Ed_Singleton_CV.docx`:

```sh
just build-version general
just build-version government
just build-version ai-technical-lead
```

Build the default CV and every maintained variant:

```sh
just build-all
```

Build a DOCX from any generated HTML file:

```sh
just docx dist/general/Ed_Singleton_CV.html dist/general/Ed_Singleton_CV.docx
```

## Fields beyond JSON Resume

The YAML follows the JSON Resume schema, plus these fields the template renders:

- `basics.clearance`: security clearance line in the header.
- `basics.availability`: optional availability line in the header.
- `work[].contract: true`: adds "(Contract)" after the position.

Quote any bullet that contains `: `, or YAML reads it as a key and value.
