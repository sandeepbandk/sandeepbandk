"""PlanCheck: compare normalized collections servicing snapshots."""
import argparse
import csv
import json
import sys
from collections import Counter, defaultdict
from datetime import date
from typing import NamedTuple

FIELDS = "account_id,plan_id,plan_type,owner,start,end,installment_cents,hold".split(",")


class Plan(NamedTuple):
    account_id: str
    plan_id: str
    plan_type: str
    owner: str
    start: date
    end: date
    installment_cents: int
    hold: str


def load(stream):
    reader = csv.reader(stream, strict=True)
    if next(reader, None) != FIELDS:
        raise ValueError("unexpected CSV header")
    plans = []
    for row in reader:
        try:
            if len(row) != len(FIELDS) or any(not v or v.strip() != v for v in row):
                raise ValueError
            account, key, kind, owner, start, end, amount, hold = row
            a, b = date.fromisoformat(start), date.fromisoformat(end)
            if (a >= b or a.isoformat() != start or b.isoformat() != end
                    or not amount.isascii() or not amount.isdigit()
                    or hold not in ('0', '1')):
                raise ValueError
            plans.append(Plan(account, key, kind, owner, a, b, int(amount), hold))
        except ValueError:
            raise ValueError(f"invalid fields on CSV line {reader.line_num}") from None
    if not plans:
        raise ValueError("empty snapshot")
    return plans


def audit(before, after):
    issues = []

    def flag(code, key, **detail):
        issues.append(dict(code=code, account_id=key[0], plan_id=key[1], **detail))

    def index(rows, side):
        by_key = defaultdict(list)
        by_account = defaultdict(list)
        for row in rows:
            by_key[row[:2]].append(row)
            by_account[row.account_id].append(row)
        for key in sorted(by_key):
            if len(by_key[key]) > 1:
                flag("DUPLICATE_KEY", key, side=side)
        for account in sorted(by_account):
            leaders = []
            for row in sorted(by_account[account], key=lambda r: (r.start, r.end, r.plan_id)):
                # Track the two furthest ends with distinct owners. A nested
                # same-owner interval must not hide a conflicting placement.
                latest = next((r for r in leaders if r.owner != row.owner and r.end > row.start),
                              leaders[0] if leaders else None)
                if latest and row.start < latest.end:
                    code = "OWNER_CONFLICT" if latest.owner != row.owner else "PLAN_OVERLAP"
                    flag(code, row[:2], side=side, other_plan=latest.plan_id)
                potential = sorted(leaders + [row], key=lambda r: r.end, reverse=True)
                leaders = [potential[0]]
                for earlier in potential[1:]:
                    if earlier.owner != leaders[0].owner:
                        leaders.append(earlier)
                        break
        return by_key

    old, new = index(before, "legacy"), index(after, "candidate")
    for key in sorted(old.keys() | new.keys()):
        if key not in old:
            flag("ADDED_PLAN", key)
        elif key not in new:
            flag("MISSING_PLAN", key)
        elif len(old[key]) == len(new[key]) == 1:
            left, right = old[key][0], new[key][0]
            for field in FIELDS[2:]:
                if getattr(left, field) != getattr(right, field):
                    if field == "hold" and left.hold == "1":
                        flag("HOLD_REMOVED", key)
                    else:
                        flag("FIELD_CHANGED", key, field=field)
    return {"status": "BLOCK" if issues else "PASS",
            "rows": {"legacy": len(before), "candidate": len(after)},
            "counts": dict(Counter(i["code"] for i in issues)), "issues": issues}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("legacy")
    parser.add_argument("candidate")
    args = parser.parse_args()
    try:
        snapshots = []
        for path in (args.legacy, args.candidate):
            with open(path, encoding="utf-8-sig", newline="") as stream:
                snapshots.append(load(stream))
        result = audit(*snapshots)
    except (OSError, ValueError, csv.Error) as exc:
        print(json.dumps({"status": "ERROR", "reason": str(exc)}), file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2))
    return int(bool(result["issues"]))


if __name__ == "__main__":
    sys.exit(main())
