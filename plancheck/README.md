# PlanCheck

**Would the migrated collections system honor the same plans, holds and servicing assignments?**

PlanCheck compares two normalized CSV snapshots locally. It emits JSON and a process exit code for a migration dry run or a pipeline check. Python 3.10+ is recommended. No external dependencies or credentials.

## Try the counterexample

From a terminal with Git and Python installed, run the commands one at a time.

```sh
git clone --depth 1 https://github.com/sandeepbandk/sandeepbandk.git
cd sandeepbandk/plancheck
python3 -m unittest -v
python3 plancheck.py examples/legacy.csv examples/legacy.csv
python3 plancheck.py examples/legacy.csv examples/candidate.csv
```

The first comparison passes. The second deliberately exits 1. Both examples contain three records totaling $325 in installment amounts. This sum is a control total across records, not a forecast of cash due.

| Evidence | Legacy | Candidate | Finding |
| --- | --- | --- | --- |
| A1 / P2 agency start | July 1 | June 29 | Changed start and two days of competing ownership |
| A1 / P2 installment | $125 | $150 | Increased by $25 |
| A2 / P3 installment | $75 | $50 | Decreased by $25 |
| A1 / P2 contact hold | On | Off | Removed hold |

Five findings result because the date change also creates an overlap. Correct the source mapping and rerun both exports. Do not remove the hold to make the files match.

## Data contract

Use the same business cutoff, time zone, currency and extract scope. Map legacy and target identifiers to stable, tokenized keys first. See [legacy.csv](examples/legacy.csv) for exact headers.

- One row per servicing period. The pair (account_id, plan_id) uniquely identifies a period. Assign distinct period IDs for transfers and amendments. Normalize both sides identically.
- plan_type describes terms, such as hardship or long_term. owner is a separate servicing assignment. An agency can service a long-term plan.
- start is inclusive and end exclusive, both ISO calendar dates. Supply a common horizon for open periods. Adjacent periods are valid. This example assumes at most one active assignment per account.
- installment_cents is a nonnegative integer. hold is 1 for suppressed contact and 0 otherwise. Treat missing or stale upstream evidence as a separate reason to stop a migration.

## Integrate

| Exit | Status | Interpretation |
| --- | --- | --- |
| 0 | PASS | Matching records and no modeled conflicts |
| 1 | BLOCK | Review JSON findings on stdout before cutover |
| 2 | ERROR | Invalid or unreadable input. Inspect stderr |

Run the command after both exports complete. Stop on any nonzero exit. The validator flags every difference, including approved changes. Resolve these with a separately reviewed baseline. It reports one overlapping predecessor per conflicting period, preferring different owners. Duplicate keys block comparison of that key. Reports include identifiers, so keep them out of public logs.

## Boundaries

This in-memory prototype uses O(n log n) time and O(n) memory. It does not verify ledger balances, ongoing payments, legal eligibility, source completeness or the correctness of two equally wrong exports. It cannot authorize customer contact. For accounts supporting concurrent subplans, define the exclusive servicing scope before applying the check.

## Contribute

Start with a failing regression test and a synthetic fixture. Never include customer records or proprietary rules. A useful next contribution would reproduce the exact CSV findings in a dbt singular test.

[MIT license](LICENSE) applies to this directory only.
