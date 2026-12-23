"""Audit financial fact schema version changes using explicit concept renames and semantic checks."""

import argparse
import json
import sys
from datetime import date, datetime, timedelta, timezone
from decimal import Decimal, InvalidOperation
from collections import defaultdict, Counter
from bisect import bisect_right
import re

def number(value):
    if isinstance(value, bool) or value is None:
        raise ValueError("expected finite number")
    try:
        n = Decimal(str(value))
    except (InvalidOperation, TypeError):
        raise ValueError(f"invalid number: {value!r}") from None
    if not n.is_finite():
        raise ValueError("non-finite number")
    return n

def positive(value):
    x = number(value)
    if x <= 0:
        raise ValueError("expected positive number")
    return x

def stamp(value):
    try:
        t = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except (ValueError, AttributeError):
        raise ValueError(f"invalid timestamp: {value!r}") from None
    if t.tzinfo is None or t.utcoffset() is None:
        raise ValueError("timestamps must include a UTC offset")
    return t.astimezone(timezone.utc)

def day(value):
    return date.fromisoformat(value)

def fmt(value):
    return format(value, "f")


def index(rows):
    out={}
    for row in rows:
        id=row["id"]
        if not isinstance(id,str) or not id.strip() or id in out:
            raise ValueError("blank or duplicate id")
        if not isinstance(row["unit"],str) or not row["unit"].strip():
            raise ValueError("invalid unit")
        if row["period_type"] not in ("instant","duration") or row["sign"] not in ("debit","credit","signed"):
            raise ValueError("invalid period_type or sign")
        out[id]=row
    return out

def audit(data):
    old,new=index(data["old"]),index(data["new"])
    renames=data.get("renames",{})
    if not set(renames)<=set(old) or not set(renames.values())<=set(new):
        raise ValueError("rename references unknown ids")
    resolved={id:renames.get(id,id) for id in old}
    if len(set(resolved.values()))!=len(resolved): raise ValueError("rename collision")
    issues,changes=[],[]
    for before,after in sorted(resolved.items()):
        if after not in new:
            issues.append({"type":"removed_concept","id":before}); continue
        if before!=after:
            changes.append({"type":"rename","from":before,"to":after})
        for k in ("unit","period_type","sign"):
            if old[before][k]!=new[after][k]:
                issues.append({"type":"semantic_change","old_id":before,"new_id":after,"field":k,
                               "before":old[before][k],"after":new[after][k]})
    for id in sorted(set(new)-set(resolved.values())):
        changes.append({"type":"added_concept","id":id})
    return {"changes":changes,"issues":issues}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("input", help="JSON input file or - for stdin")
    args = p.parse_args()
    try:
        if args.input == "-":
            data = json.load(sys.stdin)
        else:
            with open(args.input, encoding="utf-8") as source:
                data = json.load(source)
        result = audit(data)
        print(json.dumps(result, indent=2, sort_keys=True))
        return int(bool(result.get("issues")))
    except (ValueError, TypeError, KeyError, InvalidOperation, OSError, OverflowError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    sys.exit(main())
