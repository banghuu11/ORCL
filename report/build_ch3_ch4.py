"""
build_ch3_ch4.py
Xuất riêng phần báo cáo CHƯƠNG 3 (Triển khai hệ thống) và CHƯƠNG 4 (Vận hành hệ thống)
để ghép vào báo cáo chung của nhóm theo đúng quy chuẩn HUFLIT (A4, Times New Roman 13pt, giãn dòng 1.5).
"""
from pathlib import Path
from docx.enum.text import WD_ALIGN_PARAGRAPH
from build_petcare_report import (
    BASE_DIR,
    DB_DIR,
    APP_DIR,
    ELEC_DIR,
    configure_document,
    add_heading_custom,
    add_p,
    add_bullet,
    add_code_block,
    add_screenshot,
    read_src,
)

OUT_CH34 = BASE_DIR / "report" / "Bao_Cao_Chuong_3_4_PetCare.docx"


def build_ch3_ch4():
    doc = configure_document()

    # ==================== CHƯƠNG 3 ====================
    add_heading_custom(doc, "CHƯƠNG 3. TRIỂN KHAI HỆ THỐNG", 1)

    add_heading_custom(doc, "3.1. Code SQL tạo bảng (Oracle 23ai)", 2)
    add_p(doc, "Toàn bộ script được tổ chức chạy lại từ đầu qua file 00_reset_schema.sql (dọn sạch các đối tượng cũ) và 01_schema_tables.sql (tạo 17 bảng dữ liệu với IDENTITY, CHECK, FOREIGN KEY, JSON và VECTOR).")
    add_code_block(doc, "00_reset_schema.sql – Dọn sạch schema trước khi chạy lại:", read_src(DB_DIR / "00_reset_schema.sql"))
    add_code_block(doc, "01_schema_tables.sql – Tạo 17 bảng dữ liệu:", read_src(DB_DIR / "01_schema_tables.sql"))

    add_heading_custom(doc, "3.2. Code SQL thêm dữ liệu mẫu", 2)
    add_p(doc, "File 02_seed_data.sql nạp dữ liệu mẫu tiếng Việt cho đầy đủ 17 bảng, đảm bảo toàn vẹn khóa ngoại và có sẵn dữ liệu giao dịch tháng 11/2026 để kiểm thử báo cáo.")
    add_code_block(doc, "02_seed_data.sql (phần đầu – danh mục & hồ sơ):", read_src(DB_DIR / "02_seed_data.sql", 1, 130))

    add_heading_custom(doc, "3.3. View, Trigger, Stored Procedure, Function, Package và Window Function", 2)
    add_p(doc, "Mô tả nghiệp vụ & Giải thích chi tiết mã nguồn:", bold=True)
    add_bullet(doc, "4 Views (VW_KHACH_HANG, VW_THU_CUNG, VW_DAT_LICH_TONG_HOP, VW_HOA_DON_DOI_SOAT): Đóng gói câu lệnh JOIN nhiều bảng và tính sẵn tổng tiền đã thanh toán từ bảng THANH_TOAN.")
    add_bullet(doc, "TRG_KIEM_TRA_DAT_LICH (Compound Trigger): Khối BEFORE EACH ROW kiểm tra lịch MOBILE bắt buộc có địa chỉ và xe khi xác nhận; khối AFTER STATEMENT truy vấn bảng DAT_LICH để phát hiện chồng lấn khung giờ mà không gặp lỗi ORA-04091 (mutating table).")
    add_bullet(doc, "TRG_CAP_NHAT_HOA_DON_TT (Compound Trigger): Ghi nhận MA_HD bị tác động ở AFTER EACH ROW, sau đó ở AFTER STATEMENT tính tổng tiền các giao dịch SUCCESS; nếu vượt TONG_TIEN thì ném lỗi -20011, ngược lại tự động cập nhật HOA_DON.TRANG_THAI thành UNPAID, PARTIAL hoặc PAID.")
    add_bullet(doc, "TRG_INSTEAD_OF_INSERT_LICH: Trigger INSTEAD OF INSERT trên View VW_DAT_LICH_TONG_HOP cho phép chèn dữ liệu trực tiếp thông qua View.")
    add_bullet(doc, "PKG_NHAN_SU (FN_KIEM_TRA_NV_RANH & SP_PHAN_CONG_NHAN_VIEN): Kiểm tra nhân viên đang ACTIVE và không trùng ca làm việc trước khi INSERT vào PHAN_CONG; bắt NO_DATA_FOUND để báo lỗi rõ ràng.")
    add_bullet(doc, "PKG_VAN_HANH (5 Procedures): Xử lý trọn vẹn vòng đời đặt lịch (SP_TAO_DAT_LICH), gán phòng kiểm tra sức chứa SUC_CHUA (SP_DAT_LUU_TRU), tổng hợp hóa đơn (SP_LAP_HOA_DON có bắt DUP_VAL_ON_INDEX), ghi nhận thanh toán (SP_GHI_NHAN_THANH_TOAN) và hủy lịch giữ lại lịch sử (SP_HUY_DAT_LICH).")
    add_bullet(doc, "PKG_BAO_CAO (Window Functions): SP_THONG_KE_DOANH_THU_THANG sử dụng SUM(DOANH_THU) OVER (ORDER BY THANG) để tính doanh thu lũy kế, LAG(..., 1, 0) OVER (...) để đối chiếu tháng trước và RANK() OVER (...) để xếp hạng tháng. SP_XEP_HANG_DICH_VU dùng DENSE_RANK() và RATIO_TO_REPORT() tính tỷ trọng % đóng góp doanh thu từng dịch vụ.")
    add_code_block(doc, "03_views_and_triggers.sql:", read_src(DB_DIR / "03_views_and_triggers.sql"))
    add_code_block(doc, "04_plsql_packages.sql:", read_src(DB_DIR / "04_plsql_packages.sql"))

    add_heading_custom(doc, "3.4. Code tạo và truy vấn dữ liệu JSON", 2)
    add_p(doc, "Sử dụng JSON_VALUE (trích xuất thuộc tính đơn), JSON_EXISTS (lọc phần tử trong mảng allergies) và JSON_TABLE (chuyển mảng lịch sử monthlyHistory và services thành dạng bảng quan hệ để thống kê).")
    add_code_block(doc, "05_json_queries.sql:", read_src(DB_DIR / "05_json_queries.sql"))

    add_heading_custom(doc, "3.5. Code kết nối Oracle 23ai, tạo & truy vấn Vector và Giao diện ứng dụng", 2)
    add_p(doc, "Giải thích chức năng từng mô-đun ứng dụng:", bold=True)
    add_bullet(doc, "db.py: Thiết lập kết nối Oracle 23ai qua python-oracledb (Thin mode), cung cấp hàm fetch_all() và fetch_cursor() tự động chuyển đổi SYS_REFCURSOR và kiểu JSON/LOB thành JSON trả về cho API.")
    add_bullet(doc, "vector_service.py: Nạp mô hình SentenceTransformer (paraphrase-multilingual-MiniLM-L12-v2, 384 chiều), chuyển mô tả dịch vụ thành array.array('f') để cập nhật cột MO_TA_VECTOR, và thực hiện truy vấn ngữ nghĩa bằng hàm VECTOR_DISTANCE(MO_TA_VECTOR, :qvec, COSINE).")
    add_bullet(doc, "main.py: Xây dựng các endpoint REST API (FastAPI) gọi trực tiếp các Package PL/SQL (PKG_VAN_HANH, PKG_NHAN_SU, PKG_BAO_CAO) và truy vấn GRAPH_TABLE.")
    add_bullet(doc, "Giao diện Web (index.html, app.js) & Electron Desktop (electron_app/main.js): Cung cấp giao diện thao tác trực quan 6 phân hệ và đóng gói thành ứng dụng Desktop độc lập tự khởi chạy backend.")
    add_code_block(doc, "app/backend/db.py:", read_src(APP_DIR / "backend" / "db.py"))
    add_code_block(doc, "app/backend/vector_service.py:", read_src(APP_DIR / "backend" / "vector_service.py"))
    add_code_block(doc, "app/backend/main.py (trích đoạn API Đặt lịch, Thanh toán & Báo cáo):", read_src(APP_DIR / "backend" / "main.py", 180, 355))
    add_code_block(doc, "app/frontend/app.js (trích đoạn hàm gọi API & Vector Search):", read_src(APP_DIR / "frontend" / "app.js", 250, 360))
    add_code_block(doc, "electron_app/main.js – Khởi chạy Electron Desktop App kết nối FastAPI & Oracle 23ai:", read_src(ELEC_DIR / "main.js"))

    add_heading_custom(doc, "3.6. Code truy vấn sử dụng đồ thị (Property Graph)", 2)
    add_p(doc, "File 06_property_graph.sql khai báo đồ thị PETCARE_GRAPH bằng cú pháp SQL/PGQ của Oracle 23ai và thực hiện truy vấn GRAPH_TABLE để phân tích chuỗi Khách hàng – Thú cưng – Đặt lịch – Nhân viên.")
    add_code_block(doc, "06_property_graph.sql:", read_src(DB_DIR / "06_property_graph.sql"))
    doc.add_page_break()

    # ==================== CHƯƠNG 4 ====================
    add_heading_custom(doc, "CHƯƠNG 4. VẬN HÀNH HỆ THỐNG", 1)
    add_heading_custom(doc, "4.1. Kịch bản vận hành hệ thống thực tế", 2)
    add_p(
        doc,
        "Bối cảnh: Sáng ngày 10/12/2026, chị Nguyễn Thị Lan đặt dịch vụ Tắm vệ sinh cơ bản (200.000 đ) và Cắt tỉa tạo kiểu (350.000 đ) theo hình thức di động (MOBILE) tại chung cư Vinhomes Grand Park cho bé Poodle tên Mít (hồ sơ JSON ghi nhận Mít dễ lo lắng khi nghe tiếng ồn lớn). Trước khi đặt, nhân viên tư vấn dùng tính năng AI Vector Search tìm gói spa phù hợp cho chó sợ tiếng ồn. Sau đó hệ thống tạo lịch trên Xe Spa Di Động 01, kiểm tra chống trùng xe bằng Trigger (thử đặt trùng khung giờ xe báo lỗi ORA-20004), phân công Groomer Trần Thị Thảo và Tài xế Lê Hoàng Phúc, ghi nhật ký chăm sóc JSON, xuất hóa đơn 550.000 đ và ghi nhận thanh toán 2 đợt (250.000 đ chuyển khoản + 300.000 đ tiền mặt).",
    )
    add_p(
        doc,
        "Song song đó, một khách hàng khác đặt lưu trú (BOARDING) cho bé Lucky từ 12/12 đến 14/12/2026 tại phòng VIP-01; hệ thống gọi PKG_VAN_HANH.SP_DAT_LUU_TRU để kiểm tra sức chứa phòng và lưu hướng dẫn khẩu phần ăn dạng JSON.",
    )

    add_heading_custom(doc, "4.2. Luồng xử lý nghiệp vụ và kiến trúc ứng dụng minh họa", 2)
    add_p(
        doc,
        "Kiến trúc 3 tầng: Giao diện Web / Electron Desktop App ↔ API Backend (Python FastAPI + SentenceTransformer + python-oracledb) ↔ CSDL Oracle Database 23ai (17 bảng, Compound Triggers, 3 Packages PL/SQL, JSON, VECTOR, PETCARE_GRAPH).",
    )
    add_bullet(doc, "Luồng 1 (Đặt lịch & Chống trùng): UI gửi POST /api/bookings → FastAPI gọi PKG_VAN_HANH.SP_TAO_DAT_LICH → Trigger TRG_KIEM_TRA_DAT_LICH kiểm tra địa chỉ MOBILE và xung đột khung giờ XE_DICH_VU.")
    add_bullet(doc, "Luồng 2 (Lập hóa đơn & Thanh toán): SP_LAP_HOA_DON tổng hợp tiền dịch vụ/lưu trú → SP_GHI_NHAN_THANH_TOAN thêm dòng THANH_TOAN → Trigger TRG_CAP_NHAT_HOA_DON_TT tự động chuyển trạng thái UNPAID → PARTIAL → PAID.")
    add_bullet(doc, "Luồng 3 (AI Vector Search & Báo cáo Graph): FastAPI mã hóa câu truy vấn tiếng Việt thành vector 384 chiều → Oracle 23ai tính VECTOR_DISTANCE(..., COSINE) trả về Top 3 dịch vụ phù hợp nhất.")

    add_heading_custom(doc, "4.3. Hình chụp giao diện thực hiện kịch bản", 2)
    add_screenshot(doc, "01_overview.png", "Hình 4.1. Màn hình Tổng quan KPI, Xe Spa Di Động và Phòng Lưu Trú kết nối Oracle 23ai.")
    add_screenshot(doc, "02_customers_pets.png", "Hình 4.2. Quản lý Khách hàng & Hồ sơ Thú cưng lưu ghi chú sức khỏe dạng JSON.")
    add_screenshot(doc, "03_bookings_dispatch.png", "Hình 4.3. Giao diện Đặt lịch, Phân công nhân viên, Gán phòng lưu trú và Nhật ký chăm sóc.")
    add_screenshot(doc, "04_vector_search.png", "Hình 4.4. Kết quả tìm kiếm ngữ nghĩa AI Vector Search với truy vấn 'gói spa cho chó sợ tiếng ồn lớn'.")
    add_screenshot(doc, "05_invoices_payment.png", "Hình 4.5. Bảng đối soát Hóa đơn & Thanh toán nhiều đợt (trạng thái tự động cập nhật PAID).")
    add_screenshot(doc, "06_reports_graph.png", "Hình 4.6. Báo cáo doanh thu Window Functions và truy vấn đồ thị PETCARE_GRAPH.")

    doc.save(str(OUT_CH34))
    print(f"[OK] Saved Chapter 3-4 report to {OUT_CH34}")


if __name__ == "__main__":
    build_ch3_ch4()
