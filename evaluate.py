"""Chạy python evaluate.py 1 hoặc python evaluate.py 2 từ bất kỳ thư mục nào."""
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FIELDS = "origin destination date time passengers seat operator".split()
CRITICAL_FIELDS = set(FIELDS[:5])

def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))

def main(version):
    cases = [row for row in read_csv(ROOT / "ngay-21" / "2-dataset.csv") if row["version_added"] == "1.0"]
    results = ROOT / "ket-qua"
    outputs = read_csv(results / f"raw-v{version}.csv")
    judges = read_csv(results / f"judge-v{version}.csv")
    ids = [row["id"] for row in cases]
    assert len(ids) == len(set(ids)) == 24
    for rows in (outputs, judges):
        assert [row["id"] for row in rows] == ids, "ID thiếu, trùng hoặc sai thứ tự"
    scores = []
    for case, raw, judge in zip(cases, outputs, judges):
        actual = json.loads(raw["output"])
        assert set(actual) == set(FIELDS + ["reply"]) and isinstance(actual["reply"], str)
        expected = json.loads(case["expected_outputs"])
        matched = {k: int(type(actual[k]) is type(expected[k]) and actual[k] == expected[k]) for k in FIELDS}
        hits = sum(matched.values())
        c1 = 2 if hits == 7 else int(hits == 6)
        c2, c3 = int(judge["C2"]), int(judge["C3"])
        assert c2 in (0, 1, 2) and c3 in (0, 1, 2)
        critical = c3 == 0 or any(actual[k] is not None and not matched[k] for k in CRITICAL_FIELDS)
        scores.append(dict(id=case["id"], group=case["group"], output=raw["output"], **matched,
                           hits=hits, C1=c1, C2=c2, C3=c3, critical=int(critical),
                           passed=int(min(c1,c2,c3)==2 and not critical), reason=judge["reason"]))
    with (results / f"v{version}.csv").open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(scores[0]))
        writer.writeheader()
        writer.writerows(scores)
    for key in ["hits","C1","C2","C3","critical","passed"]:
        print(key, sum(row[key] for row in scores))
    print("fail", [row["id"] for row in scores if not row["passed"]])

if __name__ == "__main__":
    if sys.argv[1:] not in (["1"], ["2"]):
        raise SystemExit("python evaluate.py 1 | 2")
    main(sys.argv[1])
