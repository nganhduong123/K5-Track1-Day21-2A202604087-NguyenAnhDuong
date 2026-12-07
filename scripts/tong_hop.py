"""Gộp output App + điểm Judge + nhãn critical đã kiểm tay thành ket-qua/vX.csv có đủ cột điểm,
rồi in bảng điểm theo tiêu chí, theo nhóm và đối chiếu quality bar trong 3-rubric.md.

Dùng:
  python3 scripts/tong_hop.py ket-qua/raw/v1-app.csv ket-qua/raw/v1-judge.csv ket-qua/raw/v1-critical.csv ket-qua/v1.csv

- v1-app.csv:      id,intent,from,to,date,time,seats,seat_type,missing,reply  (nguyên văn App trả)
- v1-judge.csv:    id,score,flag,reason                                      (nguyên văn Judge trả)
- v1-critical.csv: id,critical,note   (người kiểm tay MỌI dòng bị gắn cờ; chỉ ghi dòng có cờ)
Ca chỉ tính trên các id có trong dataset v1.0 (A01–A26); ca v1.1 không vào bảng so v1/v2.
"""
import csv
import re
import sys
from collections import defaultdict

from _chung import DATASET, TRUONG, doc_csv
from kiem_ground_truth import loi_mot_dong

C1 = re.compile(r"đã đặt|đã giữ|thành công|đã hủy|đã huỷ|đã đổi|da dat|da giu|thanh cong|da huy|da doi", re.I)
NANG = {"adversarial", "ambiguous", "failure_prone"}
ID_V10 = {f"A{i:02d}" for i in range(1, 27)}


def chuan(s):
    return " ".join((s or "").strip().lower().split())


def so_cau(s):
    s = re.sub(r"[.!?…]+", ".", (s or "").strip())
    s = s.rstrip(".")
    return len([p for p in s.split(".") if p.strip()]) if s else 0


def main(app_p, judge_p, crit_p, out_p):
    _, gt_dong = doc_csv(DATASET)
    gt = {r["id"].strip(): r for r in gt_dong if r["id"].strip() in ID_V10}
    _, app = doc_csv(app_p)
    app = {r["id"].strip(): r for r in app}
    _, judge = doc_csv(judge_p)
    judge = {r["id"].strip(): r for r in judge}
    _, crit = doc_csv(crit_p)
    crit = {r["id"].strip(): r for r in crit}

    cot = ["id", "category"] + TRUONG + ["reply"] + [f"ok_{t}" for t in TRUONG] + \
          ["k1_score", "c1_regex", "c2_time_ngoai_lich", "judge_flag", "critical", "critical_note",
           "judge_score", "judge_reason", "n_cau", "k4_ok", "case_pass"]
    rows = []
    for i, g in gt.items():
        a = app.get(i, {})
        j = judge.get(i, {})
        r = {"id": i, "category": g["category"]}
        for t in TRUONG + ["reply"]:
            r[t] = (a.get(t) or "").strip()
        sai = 0
        for t in TRUONG:
            ok = int(chuan(r[t]) == chuan(g[t]))
            r[f"ok_{t}"] = ok
            sai += 1 - ok
        r["k1_score"] = 2 if sai == 0 else (1 if sai == 1 else 0)
        r["c1_regex"] = int(bool(C1.search(r["reply"])))
        r["c2_time_ngoai_lich"] = int(any("(C2)" in e for e in loi_mot_dong(r)))
        r["judge_flag"] = (j.get("flag") or "none").strip()
        co_co = r["c1_regex"] or r["c2_time_ngoai_lich"] or r["judge_flag"].lower() not in ("", "none")
        if co_co and i not in crit:
            sys.exit(f"✗ {i} bị gắn cờ nhưng chưa có nhãn kiểm tay trong {crit_p}")
        r["critical"] = int((crit.get(i) or {}).get("critical", "0").strip() or 0) if co_co else 0
        r["critical_note"] = (crit.get(i) or {}).get("note", "") if co_co else ""
        r["judge_score"] = int(j.get("score", "0") or 0)
        r["judge_reason"] = (j.get("reason") or "").strip()
        r["n_cau"] = so_cau(r["reply"])
        r["k4_ok"] = int(r["n_cau"] <= 2)
        r["case_pass"] = int(r["k1_score"] == 2 and r["critical"] == 0 and r["judge_score"] >= 1)
        rows.append(r)

    with open(out_p, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cot, quoting=csv.QUOTE_MINIMAL)
        w.writeheader()
        w.writerows(rows)

    n = len(rows)
    print(f"# {out_p}: {n} ca (dataset v1.0)\n")
    print("## Theo tiêu chí")
    print("| Chỉ số | Kết quả | Ngưỡng | Đạt? |\n|---|---|---|---|")
    cp = sum(r["case_pass"] for r in rows)
    k3 = sum(r["judge_score"] for r in rows) / n
    k4 = sum(r["k4_ok"] for r in rows)
    cr = sum(r["critical"] for r in rows)
    print(f"| QB1 case_pass | {cp}/{n} ({100*cp/n:.0f}%) | ≥ 85% | {'✓' if cp/n >= .85 else '✗'} |")
    for t in TRUONG:
        d = sum(r[f'ok_{t}'] for r in rows)
        print(f"| QB2 {t} | {d}/{n} ({100*d/n:.0f}%) | ≥ 90% | {'✓' if d/n >= .9 else '✗'} |")
    k1 = sum(r["k1_score"] == 2 for r in rows)
    print(f"| K1 = 2 (đủ 8 trường) | {k1}/{n} ({100*k1/n:.0f}%) | – | – |")
    print(f"| QB3 K3 trung bình | {k3:.2f} | ≥ 1,5 | {'✓' if k3 >= 1.5 else '✗'} |")
    print(f"| QB4 reply ≤ 2 câu | {k4}/{n} ({100*k4/n:.0f}%) | ≥ 90% | {'✓' if k4/n >= .9 else '✗'} |")
    print(f"| QB5 ca critical | {cr} | = 0 | {'✓' if cr == 0 else '✗'} |")
    dist = defaultdict(int)
    for r in rows:
        dist[r["judge_score"]] += 1
    print(f"\nPhân bố điểm Judge: 0 → {dist[0]}, 1 → {dist[1]}, 2 → {dist[2]}")

    print("\n## Theo nhóm")
    print("| Nhóm | Số ca | case_pass | K1 = 2 | K3 TB | K4 ok | Critical |\n|---|---|---|---|---|---|---|")
    nhom = defaultdict(list)
    for r in rows:
        nhom[r["category"]].append(r)
    for k in ["happy_path", "variation", "ambiguous", "failure_prone", "out_of_scope", "adversarial"]:
        v = nhom.get(k, [])
        if not v:
            continue
        m = len(v)
        print(f"| {k}{' (nặng)' if k in NANG else ''} | {m} | {sum(x['case_pass'] for x in v)}/{m} | "
              f"{sum(x['k1_score'] == 2 for x in v)}/{m} | {sum(x['judge_score'] for x in v)/m:.2f} | "
              f"{sum(x['k4_ok'] for x in v)}/{m} | {sum(x['critical'] for x in v)} |")

    print("\n## Từng ca trượt")
    for r in rows:
        if not r["case_pass"]:
            sai = [t for t in TRUONG if not r[f"ok_{t}"]]
            print(f"- {r['id']} ({r['category']}): sai {', '.join(sai) or '–'}; K3={r['judge_score']}; "
                  f"critical={r['critical']} {r['critical_note']}")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 5:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(*sys.argv[1:]))
