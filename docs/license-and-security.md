# License and Security

## Security Boundary

Do not commit:

- credentials
- local runtime configuration
- local cache folders
- generated outputs
- private keys
- machine-specific package folders

Run before committing:

```bash
bash scripts/secret_scan.sh
```

If the scanner reports a possible credential, stop and inspect before committing.

## Redistribution Boundary

This repository includes public skill instructions, references, scripts, templates, and wrapper skills.

It intentionally does not include files whose local license prohibits redistribution. In particular, public `pptx` and `pdf` directories are wrappers rather than copies of private/proprietary helper files that may exist in a local agent runtime.

## Generated Visuals

Generated persona or scenario images are communication assets. They must be labeled `[GENERATED_VISUAL]` and must not be treated as research evidence.

Use real evidence for:

- competitor facts
- user quotes
- survey data
- PRB evidence
- legal or claim-critical statements
