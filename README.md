Latest default version of my CV is available here:

	PDF: https://github.com/Singletoned/cv/blob/main/Ed_Singleton_CV.pdf
	HTML: https://github.com/Singletoned/cv/blob/main/Ed_Singleton_CV.html

## Versions

Maintained CV source variants live in `versions/`:

- `general.yml` for general software developer and data engineer roles.
- `mod-technical-lead.yml` for the MOD/Royal Navy technical lead application.

Build the default root CV as `Ed_Singleton_CV.json`, `Ed_Singleton_CV.html`, `Ed_Singleton_CV.pdf`, and `Ed_Singleton_CV.docx`:

```sh
just build
```

Build a specific variant into `dist/<version>/` as `Ed_Singleton_CV.json`, `Ed_Singleton_CV.html`, `Ed_Singleton_CV.pdf`, and `Ed_Singleton_CV.docx`:

```sh
just build-version general
just build-version mod-technical-lead
```

Build the default CV and every maintained variant:

```sh
just build-all
```

Build a DOCX from any generated HTML file:

```sh
just docx dist/general/Ed_Singleton_CV.html dist/general/Ed_Singleton_CV.docx
```
