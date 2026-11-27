# HƯỚNG DẪN BÀN GIAO & CÀI ĐẶT DỰ ÁN PETCARE (ORACLE 23AI)

## 1. Cách đóng gói để gửi cho người khác (hoặc nộp bài)
Khi nén thư mục `petcare_oracle23ai` thành file `.zip` (hoặc đẩy lên Git), bạn **KHÔNG cần** copy `.venv/` và `node_modules/` (rất nặng). Chỉ cần giữ nguyên:
- `database/` *(Toàn bộ script SQL/PL-SQL 00 -> 06 + `run_all.sql`)*
- `app/` *(Backend FastAPI + Frontend Web)*
- `electron_app/` *(Nếu muốn chạy Desktop App)*
- `report/` *(Báo cáo `.docx` và ảnh chụp)*
- `docker-compose.yml`, `setup_db.sh`, `setup_db.bat`

---

## 2. Cách người nhận chạy lại CSDL & App trên máy của họ

### Bước 1: Cài đặt & Khởi tạo Database Oracle 23ai (1 lệnh)
Yêu cầu máy người nhận đã cài **Docker Desktop**:
- **Trên macOS / Linux:**
  ```bash
  cd petcare_oracle23ai
  chmod +x setup_db.sh
  ./setup_db.sh
  ```
- **Trên Windows:** Nhấp đúp hoặc chạy `setup_db.bat` trong CMD/PowerShell.

> Script sẽ tự động bật container **Oracle 23ai**, tạo user `petcare` (mật khẩu `PetCare123` trên `FREEPDB1`), và chạy toàn bộ `run_all.sql` để tạo đủ **17 bảng, dữ liệu mẫu, View, Trigger, 3 Package PL/SQL, JSON & Property Graph**.

### Bước 2: Chạy Backend & Web App
```bash
cd petcare_oracle23ai
python3 -m venv .venv
source .venv/bin/activate        # (Windows: .venv\Scripts\activate)
pip install -r app/backend/requirements.txt

cd app/backend
uvicorn main:app --host 127.0.0.1 --port 8010
```
Mở trình duyệt tại **`http://127.0.0.1:8010`**.

### Bước 3: Đồng bộ dữ liệu AI Vector Search
Vào tab **AI Vector Search** trên giao diện web → bấm nút **"⚡ Đồng bộ Vector Dịch vụ"** (chỉ cần bấm 1 lần sau khi tạo DB mới để nạp embedding 384 chiều vào cột `MO_TA_VECTOR`).

---

## 3. Lưu ý nếu người nhận kết nối Oracle không dùng Docker
Nếu máy người nhận cài sẵn Oracle 23ai trực tiếp (hoặc dùng tên user/DSN khác), chỉ cần:
1. Mở SQL*Plus / SQL Developer chạy file `database/run_all.sql`.
2. Đổi biến môi trường trước khi chạy `uvicorn`:
   ```bash
   export ORACLE_USER=ten_user
   export ORACLE_PASSWORD=mat_khau
   export ORACLE_DSN=localhost:1521/FREEPDB1
   ```
