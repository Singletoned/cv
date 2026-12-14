# Ed Singleton's CV

Latest default (AI) version of my CV:

- PDF: https://github.com/Singletoned/cv/blob/main/Ed_Singleton_CV.pdf
- HTML: https://github.com/Singletoned/cv/blob/main/Ed_Singleton_CV.html

## Versions

All content lives in `content/`:

- `base.yml`: everything shared by every version, in
  [JSON Resume](https://jsonresume.org/schema) form.
- `ai.yml`: AI engineering roles. This is the default, copied to the repo root.
- `python.yml`: commercial Python development roles.
- `government.yml`: UK government digital and data roles.

Any other `content/<name>.yml` becomes a new version automatically.

## Building

Builds run in Docker, so the only requirements are Docker and `make` (or
[`mate`](https://pypi.org/project/make-mate/)):

```sh
make build
```

This writes `dist/<version>/Ed_Singleton_CV.{json,html,pdf,docx}` for every
version and copies the AI version to the repository root.

To see which terms in a job advert are missing from each CV, save the advert
as text somewhere in this repository (`tmp/` is ignored by Git) and run:

```sh
make ats-check advert=tmp/job.txt
```

Missing terms are listed most frequent first. Add terms the check overlooks
to `scripts/ats_terms.txt`.

To copy the committed CVs to another folder (such as a synced cloud folder),
set `CV_EXPORT_DIR` in `.env` (ignored by Git), for example
`CV_EXPORT_DIR=/Users/me/cloud/CV`, and run:

```sh
make export
```

Each version goes in its own subfolder as `Ed-Singleton-CV-<date>.{docx,html,pdf}`,
replacing the previous copies. The date is when that version was last
committed, so commit the build first.

## Editing content

A version file overrides parts of `base.yml`:

- `basics`: fields replaced in the header. Each version must set `label`
  (the headline under the name) and `summary`.
- `work`: keyed by the job's `name` in `base.yml`. Any field given replaces
  the base field.
- `drop_keywords`: skill keywords removed from this version.
- `extra_skills`: skill groups added to this version.

Bullets that differ between versions are written in `base.yml` as named
bullets (`name: text`). A version's `highlights` list picks and orders them by
name; an entry that is not a name is used as literal bullet text. A misspelt
name, job or keyword stops the build with an error.

Fields beyond JSON Resume that the template renders:

- `basics.clearance`: security clearance line in the header.
- `basics.availability`: availability line in the header.
- `work[].contract: true`: adds "(Contract)" after the position.

Quote any text that contains `: `, or YAML reads it as a key and value.
