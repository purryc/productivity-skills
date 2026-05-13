# Dependencies

This repository includes skill files, references, scripts, requirements files, and reusable templates that can be publicly distributed.

It does not bundle machine-specific runtimes, package caches, credentials, node_modules, or proprietary helper files whose license prohibits redistribution.

## Core Runtime

Recommended:

- macOS or Linux shell environment
- `bash`
- `rsync`
- `python3`
- `node`
- `npm`
- `npx`

Optional but useful:

- `pnpm`
- `LibreOffice` / `soffice`
- `pdftoppm` from Poppler
- browser automation tooling

## Python Packages

Some workflows reference optional Python packages. Check each skill-local requirements file, for example:

```bash
find skills -name "requirements*.txt" -maxdepth 4 -print
```

Install according to your environment policy. For example:

```bash
python3 -m pip install -r path/to/requirements.txt
```

## Slidev

Slidev decks generally use the npm/npx route:

```bash
npx slidev
npx slidev export
```

Some export flows may require Playwright/Chromium or browser dependencies.

## Office Conversion

PPTX/PDF/DOCX conversion and visual QA are environment-dependent. Common tools:

```bash
soffice --headless --convert-to pdf input.pptx
pdftoppm -png output.pdf page
```

## Check Command

```bash
bash scripts/check_dependencies.sh
```

Use strict mode to fail on missing recommended commands:

```bash
bash scripts/check_dependencies.sh --strict
```
