import io
import random
import unittest
from pathlib import Path
from asofaudit import audit, parse_time, HISTORY, USAGE

EX = Path(__file__).parent / "examples"


def run(h, u):
    return audit(io.StringIO(HISTORY + "\n" + h), io.StringIO(USAGE + "\n" + u), True)


def stamp(i):
    return f"2026-04-01T00:{i:02}:00Z"


class Tests(unittest.TestCase):
    def test_examples(self):
        for filename, status in [("usage.csv", "BLOCK"), ("corrected.csv", "PASS")]:
            with (EX / "history.csv").open() as h, (EX / filename).open() as u:
                result = audit(h, u)
                self.assertEqual(result["status"], status)
                self.assertNotIn("issues", result)
                self.assertEqual(result["counts"]["MATCH"], 1 if status == "BLOCK" else 5)
                if status == "BLOCK":
                    for code in ("UNKNOWN_VERSION", "STALE_VERSION", "NOT_YET_EFFECTIVE", "NOT_YET_AVAILABLE"):
                        self.assertEqual(result["counts"][code], 1)

    def test_inclusive_cutoff(self):
        h = f"A,x,v1,{stamp(1)},{stamp(2)}"
        self.assertEqual(run(h, "D,A,x,2026-04-01T01:02:00+01:00,v1")["status"], "PASS")

    def test_no_eligible(self):
        h = f"A,x,v1,{stamp(1)},{stamp(2)}"
        self.assertIsNone(run(h, f"D,A,x,{stamp(0)},v1")["issues"][0]["expected"])

    def test_isolation(self):
        h = f"A,x,v1,{stamp(1)},{stamp(2)}"
        for key in ["B,x", "A,y"]:
            self.assertEqual(run(h, f"D,{key},{stamp(5)},v1")["counts"], {"UNKNOWN_VERSION": 1})

    def test_revisions(self):
        h = f"A,x,v2,{stamp(1)},{stamp(3)}\nA,x,v1,{stamp(1)},{stamp(2)}"
        self.assertEqual(run(h, f"D,A,x,{stamp(3)},v1")["issues"][0]["expected"], "v2")

    def test_reject_ambiguous_history(self):
        row = f"A,x,v1,{stamp(1)},{stamp(2)}"
        for duplicate in [row, row.replace("v1", "v2"), row.replace(stamp(1), stamp(3))]:
            with self.assertRaises(ValueError):
                run(row+"\n"+duplicate, f"D,A,x,{stamp(3)},v1")

    def test_bad_time(self):
        for value in ["yesterday", stamp(1)[:-1], stamp(2)[:-1]+"+00:60", stamp(3)[:-1]+"-00:00"]:
            with self.assertRaises(ValueError):
                parse_time(value)

    def test_bad_rows(self):
        h = f"A,x,v1,{stamp(1)},{stamp(2)}"
        u = f"D,A,x,{stamp(3)},v1"
        for bad in ["", u+",extra", u[:-2], u+"\n"+u]:
            with self.assertRaises(ValueError):
                run(h, bad)

    def test_against_brute_force(self):
        rng = random.Random(74)
        for _ in range(30):
            pairs = rng.sample([(i,j) for i in range(30) for j in range(30)], 40)
            h = "\n".join(f"A,x,v{k},{stamp(i)},{stamp(j)}" for k,(i,j) in enumerate(pairs))
            u = "\n".join(f"d{k},A,x,{stamp(k)},missing" for k in range(30))
            rows = run(h,u)["issues"]
            self.assertEqual(len(rows), 30)
            for row in rows:
                k = int(row["decision_id"][1:])
                best = max((p for p in pairs if p[0] <= k and p[1] <= k), default=None)
                self.assertEqual(row["expected"], None if best is None else f"v{pairs.index(best)}")
