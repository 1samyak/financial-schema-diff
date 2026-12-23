# financial-schema-diff

Audit financial fact schema version changes using explicit concept renames and semantic checks.

## Why use it

Compare old and new concept fields, each id, unit, period_type (instant/duration), and sign (credit/debit/signed). Optional renames maps old IDs to new IDs; mapping is explicit and must be one-to-one. Reports missing, added, renamed, and semantic differences. No guess about equivalence, taxonomy meaning, or statement conversion. Revisions must be reviewed before migrations.

## Run

Python 3.11+; no dependencies or network access. Clone this repository, then run:

```bash
python financial_schema_diff.py example.json
python -m unittest discover -v
```

Input is a JSON object with the fields in `example.json`. Use `-` for stdin.
Results are JSON; decimal monetary results are emitted as exact decimal strings.
Exit status: 0 no findings, 1 audit findings (inspect the `issues` array), 2 invalid input.
Import `audit(data)` for the same functionality as the CLI.

Synthetic input only; use authorized sources and verify conventions against the vendor or issuer.
This tool does not supply market data, make trades, or provide investment advice. No warranty.

## License
MIT.
