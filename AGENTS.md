# Agent notes

Read `README.md` first: it explains the content layout and override rules.

- Edit `content/*.yml`, never the generated files in `dist/` or the root
  `Ed_Singleton_CV.*`. Run `make build` after editing and commit the content
  and generated files together.
- Never invent experience, figures or skills. Only add a claim the user has
  confirmed or that their own repositories show.
- The user hand-edits the YAML: keep it plain and readable.
- Check a built CV as an applicant tracking system would read it with
  `pdftotext dist/<version>/Ed_Singleton_CV.pdf -`, and against an advert with
  `make ats-check advert=<file>`.
- If `private/background.md` exists, read it: it holds Ed's own notes on
  experience and preferences not yet on the CV. It is gitignored because this
  repository is public; never commit or quote it publicly.
