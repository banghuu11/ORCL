import urllib.request
import urllib.parse
import json
import time

BASE = "http://127.0.0.1:8010"


def req(method, path, body=None):
    url = BASE + path
    data = json.dumps(body).encode("utf-8") if body is not None else None
    headers = {"Content-Type": "application/json"} if body is not None else {}
    r = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(r, timeout=120) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read().decode("utf-8"))


# Chờ server ready
for _ in range(15):
    try:
        code, ov = req("GET", "/api/overview")
        if code == 200:
            print("[1] Overview:", ov)
            break
    except Exception:
        time.sleep(1)

# 2. Sync vectors & Vector Search
print("[2] Syncing vectors (first run downloads model if not cached)...")
code, sync_res = req("POST", "/api/services/sync-vectors")
print("    Sync result:", code, sync_res)

q = urllib.parse.quote("gói spa cho chó sợ tiếng ồn lớn")
code, vec_res = req("GET", f"/api/services/vector-search?q={q}&top_k=3")
print("[3] Vector Search:", code, json.dumps(vec_res, ensure_ascii=False))

# 4. Kịch bản chị Lan & bé Mít (MA_THU_CUNG = 1)
code, bk = req("POST", "/api/bookings", {
    "ma_thu_cung": 1,
    "ma_xe": 1,
    "loai_lich": "SPA",
    "hinh_thuc": "MOBILE",
    "bat_dau": "2026-12-10T09:00:00",
    "ket_thuc": "2026-12-10T10:30:00",
    "dia_chi_phuc_vu": "Chung cư Vinhomes Grand Park, TP. Thủ Đức",
    "ghi_chu": "Chị Lan đặt tắm và cắt tỉa cho bé Mít",
    "service_ids": [1, 2]
})
print("[4] Tao lich be Mit:", code, bk)
ma_dl = bk["ma_dat_lich"]

# Test trigger trùng xe (-20004)
code_err, err_res = req("POST", "/api/bookings", {
    "ma_thu_cung": 3,
    "ma_xe": 1,
    "loai_lich": "SPA",
    "hinh_thuc": "MOBILE",
    "bat_dau": "2026-12-10T09:30:00",
    "ket_thuc": "2026-12-10T10:30:00",
    "dia_chi_phuc_vu": "Quận 2",
    "ghi_chu": "Test trung xe",
    "service_ids": [1]
})
print("[5] Test Trigger trung xe (expected 400):", code_err, err_res)

# Phân công nhân viên 2 (GROOMER) và 3 (DRIVER)
print("[6a] Phan cong GROOMER:", req("POST", f"/api/bookings/{ma_dl}/assign", {"ma_nv": 2, "vai_tro_trong_lich": "GROOMER"}))
print("[6b] Phan cong DRIVER:", req("POST", f"/api/bookings/{ma_dl}/assign", {"ma_nv": 3, "vai_tro_trong_lich": "DRIVER"}))

# Ghi nhật ký chăm sóc
print("[7] Ghi nhat ky:", req("POST", f"/api/bookings/{ma_dl}/care-log", {
    "ma_nv": 2,
    "ma_tb": 1,
    "loai_ghi_nhan": "CARE",
    "noi_dung": "Bé Mít hợp tác tốt khi dùng máy sấy giảm âm.",
    "activity": "bathing_grooming",
    "duration_minutes": 80,
    "observations": ["Hợp tác", "Da khỏe mạnh"]
}))

# Lập hóa đơn & thanh toán 2 đợt (PARTIAL -> PAID)
code, inv = req("POST", f"/api/bookings/{ma_dl}/invoice", {"phu_phi": 0, "giam_gia": 0})
print("[8] Lap hoa don:", code, inv)
ma_hd = inv["ma_hd"]
print("[9a] Thanh toan dot 1 (250k):", req("POST", f"/api/invoices/{ma_hd}/pay", {"so_tien": 250000, "phuong_thuc": "TRANSFER"}))
print("[9b] Thanh toan dot 2 (300k):", req("POST", f"/api/invoices/{ma_hd}/pay", {"so_tien": 300000, "phuong_thuc": "CASH"}))

# 10. Đặt lưu trú BOARDING cho bé Lucky (MA_THU_CUNG = 3)
code, bk2 = req("POST", "/api/bookings", {
    "ma_thu_cung": 3,
    "ma_xe": None,
    "loai_lich": "BOARDING",
    "hinh_thuc": "AT_STORE",
    "bat_dau": "2026-12-12T09:00:00",
    "ket_thuc": "2026-12-14T10:00:00",
    "ghi_chu": "Khách gửi bé Lucky 2 đêm",
    "service_ids": []
})
print("[10a] Tao lich BOARDING:", code, bk2)
print("[10b] Gan phong VIP-01:", req("POST", "/api/bookings/boarding", {
    "ma_dat_lich": bk2["ma_dat_lich"],
    "ma_phong": 3,
    "nhan_phong": "2026-12-12T09:00:00",
    "tra_phong": "2026-12-14T10:00:00",
    "notes": "Không cho ăn thịt bò"
}))

# 11. Kiểm tra báo cáo Window Function & Property Graph
code, rep = req("GET", "/api/reports")
print("[11] Reports status:", code)
print("     Monthly revenue:", rep.get("monthly_revenue"))
print("     Service ranking:", rep.get("service_ranking")[:2])
print("     Graph relations count:", len(rep.get("graph_relations", [])))
