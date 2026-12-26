"""Synthetic allocation audit. Run with Python 3 and its standard SQLite library."""
import sqlite3

# payment, account, currency, allocated cents. Each occurrence matters.
EXPECTED = [('P1', 'A', 'USD', 30000), ('P2', 'B', 'USD', 10000)]
SWAPPED = [('P1', 'B', 'USD', 30000), ('P2', 'A', 'USD', 10000)]
SQL = """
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
"""


def differences(expected, posted):
    db = sqlite3.connect(':memory:')
    try:
        for table, rows in [('expected', expected), ('posted', posted)]:
            db.execute(f'CREATE TABLE {table} (payment TEXT NOT NULL, account TEXT NOT NULL, '
                       'currency TEXT NOT NULL, cents INTEGER NOT NULL)')
            db.executemany(f'INSERT INTO {table} VALUES (?,?,?,?)', rows)
        return db.execute(SQL).fetchall()
    finally:
        db.close()


def review(rows):
    # Only for the single-currency USD fixture. Exactly $1,000 does not trigger review.
    return {key for key, balance in [('A', 115000), ('B', 118000)]
            if balance - sum(c for _, a, _, c in rows if a == key) > 100000}


if __name__ == '__main__':
    assert differences(EXPECTED, EXPECTED[::-1]) == []
    assert sorted((p, c) for p, _, _, c in EXPECTED) == sorted((p, c) for p, _, _, c in SWAPPED)
    delta = differences(EXPECTED, SWAPPED)
    assert delta == [('P1', 'A', 'USD', 30000, 1), ('P1', 'B', 'USD', 30000, -1),
                     ('P2', 'A', 'USD', 10000, -1), ('P2', 'B', 'USD', 10000, 1)]
    assert review(EXPECTED) == {'B'} and review(SWAPPED) == {'A'}
    assert differences(EXPECTED, EXPECTED[:1]) == [EXPECTED[1] + (1,)]
    assert differences(EXPECTED, EXPECTED * 2) == [r + (-1,) for r in EXPECTED]
    assert len(differences(EXPECTED, [('P1', 'A', 'EUR', 30000), EXPECTED[1]])) == 2
    split = [('P1', 'A', 'USD', 15000)] * 2
    assert differences(split, split[:1]) == [split[0] + (1,)]
    assert differences(EXPECTED, []) == [r + (1,) for r in EXPECTED]
    print('9 checks passed. Signed allocation differences:', delta)
