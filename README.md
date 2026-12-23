# Financial Schema Diff

Updating a statement taxonomy can be risky even when the new fields have familiar names. A migration might leave a concept called Assets in place but change its currency, period semantics, or sign convention.

```bash
python financial_schema_diff.py example.json
# Exit 1: one semantic change needs review.
```

The sample explicitly renames `Revenue` to `RevenueNet`. It also changes the `Assets` unit from INR to USD. The rename appears in `changes`; the unit change appears in `issues` as a semantic change.

Input `old` and `new` arrays contain concept definitions: `id`, `unit`, `period_type` (instant/duration) and `sign` (credit/debit/signed). Optional `renames` maps old IDs to new IDs. Mappings must be one-to-one; schema IDs must be unique.

The tool reports additions, removals, explicit renames and changed fields. It doesn't guess semantic equality from similarly named concepts, transform values or perform the migration. Review real taxonomy definitions and filing scope before approving changes.

Python 3.11+; no libraries. Read JSON from stdin with `-` or use `audit(data)`. Exit 0 means no issues, 1 means findings, 2 means invalid input.

```bash
python -m unittest discover -v
```

MIT license.
