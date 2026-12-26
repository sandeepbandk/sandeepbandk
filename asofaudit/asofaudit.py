"""Audit point-in-time feature selection against an append-only history."""
import argparse
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone

HISTORY = "entity,feature,version,effective_at,available_at"
USAGE = "decision_id,entity,feature,decided_at,used_version"
STAMP = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}(?:\.[0-9]{1,6})?(?:Z|[+-][0-9]{2}:[0-9]{2})")


def parse_time(value):
    if not STAMP.fullmatch(value) or value.endswith("-00:00"):
        raise ValueError("timestamps require a known offset and second precision")
    if value[-1] != "Z" and (int(value[-5:-3]) > 23 or int(value[-2:]) > 59):
        raise ValueError("invalid offset")
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00")).astimezone(timezone.utc)
    except (ValueError, OverflowError):
        raise ValueError("invalid timestamp") from None


def rows(stream, header):
    reader = csv.reader(stream, strict=True)
    fields = header.split(",")
    if next(reader, None) != fields:
        raise ValueError(f"expected header {header}")
    found = False
    for row in reader:
        if len(row) != len(fields) or any(not v or v != v.strip() for v in row):
            raise ValueError(f"invalid CSV row ending on line {reader.line_num}")
        found = True
        yield row
    if not found:
        raise ValueError("empty input")


def audit(history, usage, details=False):
    """Read two open CSV text streams and return a JSON-compatible report."""
    versions, ties = {}, set()
    events = defaultdict(list)
    for entity, feature, version, effective, available in rows(history, HISTORY):
        key = entity, feature
        pair = parse_time(effective), parse_time(available)
        if (key, version) in versions or (key, pair) in ties:
            raise ValueError("duplicate version or ambiguous ordering within a feature")
        versions[key, version] = pair
        ties.add((key, pair))
        # A version enters the eligible set only after BOTH timestamps.
        events[key].append((max(pair), 0, pair, version))

    seen, totals, issues = set(), Counter(), []
    for decision, entity, feature, stamp, used in rows(usage, USAGE):
        key = entity, feature
        if (decision, key) in seen:
            raise ValueError("duplicate decision/entity/feature")
        seen.add((decision, key))
        events[key].append((parse_time(stamp), 1, decision, used))

    for key, timeline in events.items():
        best = None
        for at, kind, data, version in sorted(timeline):
            if kind == 0:
                if best is None or data > best[0]:
                    best = data, version
                continue
            actual = versions.get((key, version))
            if actual is None:
                code = "UNKNOWN_VERSION"
            elif actual[1] > at:
                code = "NOT_YET_AVAILABLE"
            elif actual[0] > at:
                code = "NOT_YET_EFFECTIVE"
            elif best[1] != version:
                code = "STALE_VERSION"
            else:
                code = "MATCH"
            totals[code] += 1
            if details and code != "MATCH":
                issues.append(dict(decision_id=data, entity=key[0], feature=key[1],
                                   used=version, expected=best[1] if best else None,
                                   reason=code))
    result = dict(status="PASS" if totals["MATCH"] == len(seen) else "BLOCK",
                  checked=len(seen), counts=dict(totals))
    if details:
        result["issues"] = sorted(issues, key=lambda i: (i["decision_id"], i["entity"], i["feature"]))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("history")
    parser.add_argument("usage")
    parser.add_argument("--details", action="store_true", help="include identifiers in output")
    args = parser.parse_args()
    try:
        with open(args.history, encoding="utf-8-sig", newline="") as h, open(
                args.usage, encoding="utf-8-sig", newline="") as u:
            result = audit(h, u, args.details)
    except (ValueError, OSError, csv.Error) as exc:
        print(json.dumps(dict(status="ERROR", reason=str(exc))), file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2))
    return int(result["status"] != "PASS")


if __name__ == "__main__":
    sys.exit(main())
