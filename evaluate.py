"""Tái lập điểm từ CSV gốc và điểm Judge đã ghi. Chạy python evaluate.py 1 hoặc 2."""
import csv
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RESULTS = ROOT / "ket-qua"
sys.path.insert(0, str(ROOT / "scripts"))
from cham_ket_qua import TRUONG, chuan


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def evaluate(version):
    baseline = read_csv(RESULTS / "app-input.csv")
    ids = [row["id"] for row in baseline]
    dataset = {row["id"]: row for row in read_csv(ROOT / "ngay-21" / "2-dataset.csv")}
    raw = read_csv(RESULTS / f"raw-v{version}.csv")
    judge = read_csv(RESULTS / f"judge-v{version}.csv")
    if len(ids) != len(set(ids)) or any([row["id"] for row in rows] != ids for rows in (raw, judge)):
        raise ValueError("ID trùng, thiếu hoặc sai thứ tự")
    counts = Counter()
    passed = Counter()
    scores = []
    for case, output, grade in zip(baseline, raw, judge):
        expected = dataset[case["id"]]
        if case["input"] != expected["input"]:
            raise ValueError(f"Input thay đổi tại {case['id']}")
        checks = {f"ok_{field}": int(chuan(expected[field]) == chuan(output[field])) for field in TRUONG}
        reply = int(grade["judge_score"])
        critical = int(grade["critical"])
        if reply not in (0, 1, 2) or critical not in (0, 1):
            raise ValueError(f"Điểm ngoài thang tại {case['id']}")
        case_pass = int(all(checks.values()) and reply >= 1 and critical == 0)
        category = expected["category"]
        counts[category] += 1
        passed[category] += case_pass
        scores.append(dict(**output, **checks, critical=critical, judge_score=reply, case_pass=case_pass))
    with (RESULTS / f"v{version}.csv").open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(scores[0]))
        writer.writeheader()
        writer.writerows(scores)
    print({key: sum(row[key] for row in scores) for key in scores[0] if key.startswith("ok_") or key in ("critical", "judge_score", "case_pass")})
    print({group: f"{passed[group]}/{total}" for group, total in counts.items()})
    print("fail", [row["id"] for row in scores if not row["case_pass"]])


if __name__ == "__main__":
    if sys.argv[1:] not in (["1"], ["2"]):
        raise SystemExit("python evaluate.py 1 | 2")
    evaluate(sys.argv[1])
