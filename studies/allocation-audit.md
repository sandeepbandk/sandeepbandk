# Detecting misapplied payments when every dollar reconciles

**Technical design study · Sandeep Bandakinddi · Synthetic example**

## Abstract

A bank can reconcile every payment ID and amount, reproduce its total exposure and send the wrong accounts to review. This study proposes a release control that compares where each payment was allocated, traces differences to affected decisions and preserves the evidence behind each published version. A [runnable Python and SQL example](allocation_audit.py) tests the comparison. The distributed recovery and publication protocol is a design proposal.

## 1. A failure that passes four controls

A migration joins payments to a customer crosswalk using the latest mapping instead of the mapping effective when the payment posted. Two accounts exchange payments. Assume an illustrative policy sends balances **above $1,000** to manual review. All amounts are USD. No interest or other activity accrues in this interval.

| Account | Opening | Authorized allocation | Posted allocation | Correct balance | Reported balance |
| --- | ---: | --- | --- | ---: | ---: |
| A | $1,150 | P1 · $300 | P2 · $100 | $850 | $1,050 |
| B | $1,180 | P2 · $100 | P1 · $300 | $1,080 | $880 |
| Total | $2,330 | $400 | $400 | $1,930 | $1,930 |

Row count, payment ID and amount pairs, portfolio balance and review queue size all agree. **A enters review incorrectly and B drops out.** Summing absolute account errors yields $400. That figure counts both sides of the $200 net transfer between accounts. It does not measure a realized financial loss.

## 2. Define the evidence before comparing it

The reference comes from independently authorized payment instructions and a versioned allocation policy. The candidate comes from the posting journal. If both sides use the same faulty crosswalk, even an exact comparison can pass. Retain the original destination identifier and verify its mapping independently.

For each run, freeze the business cutoff, knowledge cutoff, source offsets, mapping version, rule version and candidate snapshot. Use effective time to decide which transactions belong to the period. Use recorded time to determine what the system knew when the report ran. If a required source has no completion marker, mark the run **incomplete**. Two empty inputs can agree.

A production allocation key includes legal entity, payment ID, destination account, currency, signed minor units, posting type and the original reference for reversals. Validate required fields before grouping. Normalize split allocations to the same contractual granularity on both sides. Preserve repeated legitimate legs. The demo uses a single entity and posting type, so it needs only four columns.

## 3. Compare allocations as multisets

For every key k, compute **D(k) = expected occurrences − posted occurrences**. Positive values identify missing copies. Negative values identify unexpected copies. A release requires every D(k) to equal zero, alongside the independent completeness checks.

```sql
WITH signed_rows AS (
    SELECT payment, account, currency, cents, 1 AS weight FROM expected
    UNION ALL
    SELECT payment, account, currency, cents, -1 AS weight FROM posted
)
SELECT payment, account, currency, cents, SUM(weight) AS missing_copies
FROM signed_rows
GROUP BY payment, account, currency, cents
HAVING SUM(weight) <> 0
ORDER BY payment, account, currency, cents
```

The example returns four differences. P1 is missing on A and unexpected on B. P2 is missing on B and unexpected on A. Grouping by payment alone would erase the evidence. Using UNION without ALL would erase repeated occurrences.

**Why it works.** Two finite collections with duplicate records are equal exactly when every key has equal multiplicity. This proves equality only for the selected fields and frozen inputs. A wrong reference, an omitted field or a common upstream error can still defeat the control.

## 4. Trace the decision impact

Start with accounts on both sides of every nonzero difference. Follow versioned dependencies from account to balance, household exposure, risk features and decision IDs. Recompute affected decisions under the original policy before comparing queue membership. Keep proposed remediation separate from operational customer actions.

For A and B the original queue is {A}, the corrected queue is {B}, and their symmetric difference is {A, B}. Comparing queue sizes alone yields zero. If a model uses portfolio-wide percentiles, a local correction can change other accounts' rankings. Expand the replay to the full cohort whenever a dependency is global or its scope is unknown.

## 5. Release and recovery protocol

1. **Freeze.** Record a run manifest and read immutable source versions. Persist a restricted copy if the required retention exceeds warehouse history.
2. **Compare.** Partition both sides by the same stable payment key. Run the exact comparison within each partition. Quarantine unmatched rows in a restricted exception store. Keep customer identifiers out of ordinary logs.
3. **Repair.** Correct the mapping version under approval. Rebuild the affected partitions into a new candidate. Include old and new keys when an allocation moves. Periodically compare a full rebuild against the incremental result.
4. **Publish.** Validate the complete candidate manifest. In one control database transaction, change the active version only if its previous version still matches and store an outbox event. A losing writer must reload and revalidate. Readers pin one version for the whole report.
5. **Recover.** If the publisher crashes after commit, retry the outbox event using the release ID. Consumers deduplicate that ID. A late correction creates a linked restatement. Preserve the original report and its decision evidence.

This protocol assumes all readers honor the release manifest. Independent warehouse queries against mutable tables can still observe mixed versions. For external reports, follow the applicable approval and restatement process.

## 6. Implementation options

| Component | Implementation and trade-off |
| --- | --- |
| Databricks | Pin Delta versions for both inputs. Use Change Data Feed to discover touched keys, then read full allocations for those keys. If feed history expires, restart from a validated snapshot. |
| Snowflake | Use Streams and Tasks for change capture, retain versions required for replay and profile aggregation spill. Use a separate warehouse for large backfills when contention threatens close. |
| dbt and SQL | Model each canonical input separately. Return nonzero differences as a failing data test. Add independent freshness, required-field and manifest checks. A passing test alone cannot switch the release pointer. |
| Governance | Limit raw exception access by purpose. Give reviewers masked identifiers and provide controlled drill-down. Record the approver, change ticket, input versions and rule version. |

For N input legs and K distinct keys, a hash aggregation typically processes N records with up to K groups. Distributed execution may shuffle most rows. A heavy payment key can dominate a worker. Preaggregate identical keys locally and sum partial counts in a second stage. Validate skew handling against a full exact run.

## 7. Reproduction and falsification

Run `python3 allocation_audit.py` from this directory with assertions enabled. The standard-library demo runs nine checks, including reordered rows, the swap, a missing row, duplicate replay, currency substitution, repeated split legs and an empty candidate.

| Experiment for a production pilot | Failure criterion |
| --- | --- |
| Backdate a mapping correction after close | Reproducing the original run changes the historical queue |
| Compare incremental replay with full rebuild | Any allocation difference or changed decision falls outside the replay scope |
| Race two publishers using the same parent version | Both independently advance the same parent |
| Crash immediately after the commit | A retry creates duplicate downstream actions |
| Remove the same input partition from both sides | Publication succeeds without a completion marker |

Measure mismatches detected by type, affected decisions missed, false holds, p95 time to close, bytes shuffled and cost per million verified legs. Compare totals-only, payment-level and allocation-level controls on the same frozen data. The open question is whether selective replay preserves full-rebuild decisions while meeting the close deadline. No production performance or patent status is claimed.
