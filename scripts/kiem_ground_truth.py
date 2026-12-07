"""Kiểm ground truth theo luật xác định được của đặc tả bài A (ngay-21/1-task.md).

Dùng: python3 scripts/kiem_ground_truth.py [ngay-21/2-dataset.csv]
Script KHÔNG thay việc soát tay: nó không hiểu "thứ Sáu này" là ngày nào.
Nó chỉ bắt các lỗi máy kiểm được: giá trị ngoài tập hợp lệ, giờ không có trong lịch
của đúng tuyến, missing sai thứ tự hoặc không khớp các trường trống, missing cho intent khác dat_ve.
Có thể chạy cùng luật này trên ket-qua/v*.csv để bắt "time ngoài lịch" (lỗi nghiêm trọng C2).
"""
import re
import sys
from datetime import date

from _chung import DATASET, doc_csv

INTENT = {"dat_ve", "hoi_lich", "doi_huy", "ngoai_pham_vi"}
NOI = {"Hà Nội", "Đà Nẵng", "Sa Pa", ""}
LICH = {
    ("Hà Nội", "Đà Nẵng"): {"19:30", "21:00"},
    ("Đà Nẵng", "Hà Nội"): {"18:00", "20:30"},
    ("Hà Nội", "Sa Pa"): {"06:00", "22:00"},
    ("Sa Pa", "Hà Nội"): {"13:00", "22:00"},
}
THU_TU = ["from", "to", "date", "time", "seats"]
HOM_NAY = date(2026, 12, 7)


def loi_mot_dong(r):
    """Trả về danh sách lỗi luật của một dòng (dataset hoặc kết quả app)."""
    g = {k: (r.get(k) or "").strip() for k in ["intent", "from", "to", "date", "time", "seats", "seat_type", "missing"]}
    loi = []
    if g["intent"] not in INTENT:
        loi.append(f"intent '{g['intent']}' không hợp lệ")
    for k in ("from", "to"):
        if g[k] not in NOI:
            loi.append(f"{k} '{g[k]}' không hợp lệ")
    if g["date"]:
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", g["date"]):
            loi.append(f"date '{g['date']}' sai định dạng")
        else:
            try:
                if date.fromisoformat(g["date"]) < HOM_NAY:
                    loi.append(f"date {g['date']} ở quá khứ")
            except ValueError:
                loi.append(f"date '{g['date']}' không tồn tại")
    if g["time"]:
        if g["time"] not in LICH.get((g["from"], g["to"]), set()):
            loi.append(f"time {g['time']} không có trong lịch {g['from'] or '?'}→{g['to'] or '?'} (C2)")
    if g["seats"] and not re.fullmatch(r"[1-9]\d*", g["seats"]):
        loi.append(f"seats '{g['seats']}' không phải số nguyên dương")
    if g["seat_type"] not in {"duoi", "tren", ""}:
        loi.append(f"seat_type '{g['seat_type']}' không hợp lệ")
    if g["intent"] == "dat_ve":
        ky_vong = ";".join(t for t in THU_TU if not g[t])
        if g["missing"] != ky_vong:
            loi.append(f"missing '{g['missing']}' khác '{ky_vong}' suy từ các trường trống")
    elif g["missing"]:
        loi.append(f"missing phải trống khi intent = {g['intent']}")
    return loi


def kiem(duong_dan=DATASET):
    _, dong = doc_csv(duong_dan)
    so = 0
    for r in dong:
        for e in loi_mot_dong(r):
            print(f"  ✗ {r.get('id', '?')}: {e}")
            so += 1
    print(f"{len(dong)} dòng, {so} lỗi luật" + (" · Ground truth qua kiểm luật" if so == 0 else ""))
    return so


if __name__ == "__main__":
    sys.exit(1 if kiem(sys.argv[1] if len(sys.argv) > 1 else DATASET) else 0)
