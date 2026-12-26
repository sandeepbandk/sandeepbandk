# AsOfAudit

**Could the model have seen this feature version when it made the decision?**

A payment takes effect at 09:00. The feature store first exposes it at 10:15. A training job reconstructing a 10:00 decision uses the 09:00 timestamp alone and leaks information from the future. AsOfAudit checks actual version IDs against both clocks.

Python 3.10+ · Standard library · CLI and Python API · [MIT](LICENSE)

## Run the example

Clone the repository and run each command separately. No database or cloud account is required.

```sh
git clone --depth 1 https://github.com/sandeepbandk/sandeepbandk.git
cd sandeepbandk/asofaudit
python3 -m unittest -v
python3 asofaudit.py examples/history.csv examples/usage.csv --details
python3 asofaudit.py examples/history.csv examples/corrected.csv
```

The first comparison deliberately exits 1. The second exits 0. Optionally run `python3 -m pip install .` in a virtual environment to install the `asofaudit` command. This is a source distribution in GitHub, not a PyPI release.

| Decision | Used | Expected | Explanation |
| --- | --- | --- | --- |
| D1 at 10:00 | v2 | v1 | v2 arrived at 10:15 |
| D2 at 10:15 | v2 | v2 | The cutoff includes exact ties |
| D3 at 10:30 | v1 | v2 | A newer eligible value exists |
| D4 at 11:30 | v3 | v2 | The scheduled change takes effect at noon |
| D5 at 12:30 | v9 | v3 | The history contains no v9 |

All examples are synthetic UTC timestamps. Never replace an observed log to make an audit pass. The corrected fixture represents the decisions a corrected pipeline would produce.

## Export two CSVs

1. [Feature history](examples/history.csv) contains entity, feature, version, effective_at and available_at. Use the earliest time that version was accessible on the actual serving path. A warehouse load time might differ.
2. [Usage](examples/usage.csv) contains decision_id, entity, feature, decided_at and used_version. Capture the version the model actually read. Use the feature retrieval cutoff if the decision ran later.

Headers and order must match. Use ISO timestamps with seconds, up to six fractional digits and Z or a known numeric offset. Use stable pseudonymous keys. No feature values are required. Summary output excludes identifiers. Only enable --details in a restricted environment.

## Selection rule

Within each entity and feature, a row qualifies once both timestamps are at or before the cutoff. Prefer the latest effective time, breaking ties by latest availability. A late correction to an older effective time does not supersede a more recent effective state. Duplicate versions, ambiguous timestamp pairs, duplicate usage keys and malformed or empty inputs fail closed.

The implementation sorts activation events and decisions together, placing activations first at equal times. It tracks the best eligible version per series without constructing a history-by-decision join. With N total input records this takes O(N log N) time and O(N) memory. The tests compare 900 synthetic cutoffs with an exhaustive search.

## Use in a pipeline

```python
from asofaudit import audit

with open("examples/history.csv") as history, open("examples/usage.csv") as usage:
    report = audit(history, usage)
    print(report["counts"])
```

| CLI exit | Meaning | Next step |
| --- | --- | --- |
| 0 | PASS | All supplied usage rows match the stated rule |
| 1 | BLOCK | Inspect mismatches before publishing the dataset |
| 2 | ERROR | Correct the input or invocation |

Each mismatch has one reason, in priority order: unknown version, unavailable at cutoff, not yet effective, then stale version. A missing eligible version is null in detailed output.

## Limits and contributions

This checks a latest-state feature contract. It does not establish source completeness, detect missing decisions, validate feature values or support expiry, retraction or intentionally lagged features. Independently reconcile export counts and clock accuracy. For larger jobs partition by entity and feature, keeping the full history for each series together.

A useful extension is a dbt singular test against these fixtures. Contributions should include synthetic counterexamples, expected version IDs and a test showing agreement with the reference policy.
