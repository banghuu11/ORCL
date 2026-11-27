"""
build_petcare_report.py
Tạo báo cáo đồ án hoàn chỉnh (.docx) cho đề tài PetCare theo chuẩn HUFLIT:
- Khổ giấy A4, font Times New Roman cỡ 13pt, giãn dòng 1.5, canh đều 2 lề.
- Đầy đủ Trang bìa, Chương 1, Chương 2 (đầy đủ 17 bảng chi tiết cột + R01-R13 + JSON/Graph/Vector),
  Chương 3 (đầy đủ code SQL/PL-SQL/Python/UI + giải thích chi tiết từng đoạn code),
  Chương 5 (Kịch bản + Luồng xử lý + 6 ảnh chụp thật), Chương 6 (Kết luận + Tài liệu tham khảo IEEE).
"""
from pathlib import Path
from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

BASE_DIR = Path("/Users/huubang/.gemini/antigravity/scratch/petcare_oracle23ai")
DB_DIR = BASE_DIR / "database"
APP_DIR = BASE_DIR / "app"
ELEC_DIR = BASE_DIR / "electron_app"
SHOT_DIR = BASE_DIR / "report" / "screenshots"
OUT_PATH = BASE_DIR / "report" / "Bao_Cao_Do_An_PetCare.docx"


def set_cell_shading(cell, fill_hex: str):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill_hex)
    tcPr.append(shd)


def configure_document() -> Document:
    doc = Document()
    for sec in doc.sections:
        sec.page_width = Cm(21.0)
        sec.page_height = Cm(29.7)
        sec.top_margin = Cm(2.0)
        sec.bottom_margin = Cm(2.0)
        sec.left_margin = Cm(3.0)
        sec.right_margin = Cm(2.0)

    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    normal.font.size = Pt(13)
    normal.paragraph_format.line_spacing = 1.5
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    return doc


def add_heading_custom(doc: Document, text: str, level: int = 1):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12 if level == 1 else 8)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = True
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    run = p.add_run(text)
    run.font.name = "Times New Roman"
    run.bold = True
    if level == 1:
        run.font.size = Pt(16)
        run.font.color.rgb = RGBColor(0x0F, 0x52, 0x57)
    elif level == 2:
        run.font.size = Pt(14)
        run.font.color.rgb = RGBColor(0x13, 0x4E, 0x4A)
    else:
        run.font.size = Pt(13)
        run.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)
    return p


def add_p(doc: Document, text: str, bold: bool = False, italic: bool = False, align=WD_ALIGN_PARAGRAPH.JUSTIFY):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_after = Pt(6)
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(13)
    r.bold = bold
    r.italic = italic
    return p


def add_bullet(doc: Document, text: str):
    p = doc.add_paragraph(style="List Bullet")
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = 1.5
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(13)
    return p


def add_code_block(doc: Document, title: str, code_text: str):
    add_p(doc, title, bold=True, italic=True, align=WD_ALIGN_PARAGRAPH.LEFT)
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    set_cell_shading(cell, "F1F5F9")
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run(code_text.strip())
    r.font.name = "Courier New"
    r.font.size = Pt(9.5)
    doc.add_paragraph()


def add_table_data(doc: Document, headers: list[str], rows: list[list[str]]):
    tbl = doc.add_table(rows=1 + len(rows), cols=len(headers))
    tbl.style = "Table Grid"
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    for j, h in enumerate(headers):
        cell = tbl.cell(0, j)
        set_cell_shading(cell, "0F766E")
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h)
        r.font.name = "Times New Roman"
        r.font.size = Pt(11.5)
        r.bold = True
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            cell = tbl.cell(i + 1, j)
            if i % 2 == 1:
                set_cell_shading(cell, "F8FAFC")
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.line_spacing = 1.2
            r = p.add_run(str(val))
            r.font.name = "Times New Roman"
            r.font.size = Pt(11.5)
    doc.add_paragraph()


def add_screenshot(doc: Document, filename: str, caption: str):
    img_path = SHOT_DIR / filename
    if not img_path.exists():
        return
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(6)
    p_img.paragraph_format.space_after = Pt(3)
    p_img.add_run().add_picture(str(img_path), width=Inches(6.0))
    add_p(doc, caption, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER)


def read_src(path: Path, start: int = 1, end: int | None = None) -> str:
    lines = path.read_text(encoding="utf-8").splitlines()
    selected = lines[start - 1 : end] if end else lines[start - 1 :]
    return "\n".join(selected)


def build():
    doc = configure_document()

    # ==================== TRANG BÌA ====================
    add_p(doc, "TRƯỜNG ĐẠI HỌC NGOẠI NGỮ – TIN HỌC THÀNH PHỐ HỒ CHÍ MINH", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    add_p(doc, "KHOA CÔNG NGHỆ THÔNG TIN", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    doc.add_paragraph("\n")
    add_p(doc, "BÁO CÁO ĐỒ ÁN HỌC PHẦN", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    add_p(doc, "CÁC HỆ QUẢN TRỊ CƠ SỞ DỮ LIỆU", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    doc.add_paragraph("\n")
    add_p(
        doc,
        "ĐỀ TÀI:\nPHÂN TÍCH VÀ THIẾT KẾ CƠ SỞ DỮ LIỆU CHO HỆ THỐNG QUẢN LÝ DỊCH VỤ PET SPA & KHÁCH SẠN THÚ CƯNG DI ĐỘNG (PETCARE)",
        bold=True,
        align=WD_ALIGN_PARAGRAPH.CENTER,
    )
    doc.add_paragraph("\n\n")
    add_p(doc, "Giảng viên hướng dẫn: ThS. Trần Anh Duy", bold=True, align=WD_ALIGN_PARAGRAPH.LEFT)
    add_p(doc, "Danh sách thành viên:", bold=True, align=WD_ALIGN_PARAGRAPH.LEFT)
    add_p(doc, "   1. 23DH...... – ..................................................", align=WD_ALIGN_PARAGRAPH.LEFT)
    add_p(doc, "   2. 23DH...... – ..................................................", align=WD_ALIGN_PARAGRAPH.LEFT)
    add_p(doc, "   3. 23DH...... – ..................................................", align=WD_ALIGN_PARAGRAPH.LEFT)
    doc.add_paragraph("\n\n")
    add_p(doc, "THÀNH PHỐ HỒ CHÍ MINH – THÁNG 12 NĂM 2026", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    doc.add_page_break()

    # ==================== CHƯƠNG 1 ====================
    add_heading_custom(doc, "CHƯƠNG 1. GIỚI THIỆU ĐỀ TÀI", 1)
    add_heading_custom(doc, "1.1. Mô tả mô hình kinh doanh của đề tài", 2)
    add_p(
        doc,
        "Trong môi trường đô thị, nhu cầu chăm sóc thú cưng bao gồm vệ sinh, tắm, cắt tỉa lông, chăm sóc định kỳ và lưu trú ngắn hạn ngày càng tăng. Tuy nhiên, quá trình tiếp nhận yêu cầu, ghi nhận lưu ý sức khỏe, điều phối nhân sự, phương tiện di động và quản lý phòng lưu trú dễ phát sinh sai sót nếu chỉ xử lý bằng sổ tay hoặc tệp rời rạc. Vì vậy, nhóm đề xuất PetCare – hệ thống thông tin phục vụ mô hình Pet Spa & Khách sạn thú cưng di động trên nền tảng Oracle Database 23ai.",
    )
    add_bullet(doc, "Dịch vụ spa & cắt tỉa: tắm, sấy, vệ sinh tai, cắt móng, chải lông, tỉa lông theo lịch hẹn; triển khai tại cơ sở (AT_STORE) hoặc tại địa chỉ khách bằng xe chuyên dụng (MOBILE).")
    add_bullet(doc, "Dịch vụ lưu trú (BOARDING): tiếp nhận thú cưng tại khu lưu trú (chỉ áp dụng AT_STORE), phân phòng theo sức chứa, theo dõi nhận/trả phòng và nhật ký chăm sóc hàng ngày.")
    add_bullet(doc, "Nguồn lực khởi đầu: quy mô 2–5 nhân sự (Quản lý, Nhân viên spa/groomer, Nhân viên chăm sóc lưu trú, Tài xế/điều phối) với vốn tham khảo 80–200 triệu đồng.")

    add_table_data(
        doc,
        ["Tác nhân", "Vai trò trong hệ thống"],
        [
            ["Khách hàng", "Cung cấp hồ sơ chủ nuôi và thú cưng; đặt lịch; theo dõi tình trạng; thanh toán."],
            ["Nhân viên chăm sóc/spa", "Tiếp nhận lịch được phân công, cập nhật tiến độ và nhật ký chăm sóc."],
            ["Nhân viên điều phối/tài xế", "Điều phối xe và lịch di động, đảm bảo không trùng phương tiện."],
            ["Quản lý", "Phê duyệt lịch, quản lý dịch vụ/giá, nhân sự, phòng, thiết bị và xem báo cáo."],
        ],
    )

    add_heading_custom(doc, "1.2. Trình bày chi tiết các vấn đề về quản lý thông tin", 2)
    add_bullet(doc, "Quản lý khách hàng & thú cưng: lưu mã khách hàng, họ tên, SĐT duy nhất, email, địa chỉ; hồ sơ thú cưng gồm tên, loài, giống, cân nặng và ghi chú sức khỏe dạng JSON.")
    add_bullet(doc, "Quản lý danh mục dịch vụ & giá: lưu đơn giá niêm yết và mô tả, đồng thời chụp lại đơn giá áp dụng (snapshot) vào chi tiết đặt lịch/lưu trú khi khách xác nhận.")
    add_bullet(doc, "Quản lý lịch hẹn, xe di động & phòng lưu trú: kiểm tra xung đột thời gian của xe (MOBILE), sức chứa phòng (BOARDING) và ca làm của nhân viên.")
    add_bullet(doc, "Quản lý hóa đơn, thanh toán & an toàn dữ liệu: một lịch tối đa một hóa đơn, một hóa đơn có thể thanh toán nhiều đợt; tổng tiền SUCCESS không vượt tổng hóa đơn; không xóa cứng giao dịch.")

    add_heading_custom(doc, "1.3. Trình bày chi tiết về nghiệp vụ của doanh nghiệp", 2)
    add_bullet(doc, "Nhóm nghiệp vụ cập nhật & lưu trữ: tiếp nhận khách hàng, tạo hồ sơ thú cưng, cấu hình dịch vụ, phòng, xe, nhân sự và thiết bị.")
    add_bullet(doc, "Nhóm nghiệp vụ theo dõi vận hành: đặt lịch spa/lưu trú, kiểm tra khả dụng, phân công nhân viên/xe, ghi nhật ký chăm sóc, lập hóa đơn, thanh toán và xử lý hủy lịch.")
    add_bullet(doc, "Nhóm nghiệp vụ thống kê & quản trị: thống kê doanh thu thực thu theo tháng, xếp hạng dịch vụ, theo dõi hiệu suất nhân viên/thiết bị và phân tích mối liên kết khách hàng.")
    doc.add_page_break()

    # ==================== CHƯƠNG 2 ====================
    add_heading_custom(doc, "CHƯƠNG 2. PHÂN TÍCH THIẾT KẾ CƠ SỞ DỮ LIỆU", 1)
    add_heading_custom(doc, "2.1. Mô hình quan hệ thực thể (ERD) và mô tả thực thể, quan hệ, ràng buộc", 2)
    add_p(
        doc,
        "CSDL PetCare được thiết kế trên Oracle Database 23ai gồm 17 bảng (13 bảng nghiệp vụ cốt lõi + 1 bảng thiết bị THIET_BI + 3 bảng thống kê META_DATA_*). Khóa chính dùng NUMBER(10) phát sinh bằng IDENTITY, văn bản tiếng Việt dùng NVARCHAR2, tiền tệ dùng NUMBER(14,2), thời gian dùng TIMESTAMP, dữ liệu bán cấu trúc dùng kiểu JSON và dữ liệu tìm kiếm ngữ nghĩa dịch vụ dùng kiểu VECTOR(384, FLOAT32).",
    )
    add_p(doc, "[Ghi chú trình bày: Chèn Hình 2.1 – Sơ đồ ERD tổng quan 17 bảng tại vị trí này trước khi in nộp.]", italic=True)

    add_heading_custom(doc, "Ràng buộc nghiệp vụ và toàn vẹn dữ liệu (R01–R13)", 3)
    rules = [
        "R01 – Định danh: Mỗi bảng có khóa chính không NULL, không trùng; khóa ngoại tham chiếu bản ghi tồn tại.",
        "R02 – Hồ sơ chủ nuôi: Một thú cưng thuộc đúng một khách hàng; không xóa chủ nuôi đã có giao dịch.",
        "R03 – Trạng thái hợp lệ: Các cột loại, vai trò, hình thức và trạng thái dùng CHECK miền giá trị.",
        "R04 – Khoảng thời gian: BAT_DAU < KET_THUC_DU_KIEN; NHAN_PHONG < TRA_PHONG.",
        "R05 – Loại dịch vụ: SPA có thể AT_STORE/MOBILE; BOARDING chỉ AT_STORE và gắn DAT_LUU_TRU.",
        "R06 – Đặt xe: Lịch MOBILE phải có địa chỉ và xe khi CONFIRMED/IN_PROGRESS; một xe không có 2 lịch giao nhau.",
        "R07 – Phòng lưu trú: Không phân phòng MAINTENANCE/INACTIVE; tổng thú cưng lưu trú đồng thời <= SUC_CHUA.",
        "R08 – Nhân sự: Không giao nhân viên INACTIVE; kiểm tra trùng lịch phân công theo khoảng thời gian.",
        "R09 – Giá và tính tiền: Đơn giá, số lượng, phí >= 0; TONG_TIEN = TIEN_DICH_VU + TIEN_LUU_TRU + PHU_PHI - GIAM_GIA >= 0.",
        "R10 – Thanh toán: Tổng giao dịch SUCCESS không vượt TONG_TIEN; trạng thái hóa đơn tự động cập nhật UNPAID/PARTIAL/PAID.",
        "R11 – Nhất quán dữ liệu: Nhật ký và chi tiết dịch vụ phải cùng phiếu đặt lịch; nhật ký có thể liên kết THIET_BI (MA_TB).",
        "R12 – Dữ liệu JSON: Các cột JSON phải hợp lệ về cú pháp và thống nhất schema.",
        "R13 – Lịch sử: Không xóa cứng hóa đơn/giao dịch; lịch hủy lưu trạng thái CANCELLED phục vụ báo cáo.",
    ]
    for r in rules:
        add_bullet(doc, r)

    add_heading_custom(doc, "2.2. Thiết kế chi tiết 17 bảng dữ liệu và tổng hợp khóa ngoại", 2)
    tables_spec = [
        ("2.2.1. Bảng KHACH_HANG", [
            ["1", "MA_KH", "NUMBER(10)", "Mã khách hàng duy nhất", "PK, IDENTITY"],
            ["2", "HO_TEN", "NVARCHAR2(100)", "Họ và tên khách hàng", "NOT NULL"],
            ["3", "SDT", "VARCHAR2(15)", "Số điện thoại liên hệ", "NOT NULL, UNIQUE"],
            ["4", "EMAIL", "VARCHAR2(150)", "Email, có thể để trống", "UNIQUE"],
            ["5", "DIA_CHI", "NVARCHAR2(255)", "Địa chỉ liên hệ/giao nhận", "Cho phép NULL"],
            ["6", "NGAY_TAO", "TIMESTAMP", "Thời điểm tạo hồ sơ", "DEFAULT SYSTIMESTAMP"],
            ["7", "TRANG_THAI", "VARCHAR2(15)", "ACTIVE / INACTIVE", "CHECK"],
        ]),
        ("2.2.2. Bảng THU_CUNG", [
            ["1", "MA_THU_CUNG", "NUMBER(10)", "Mã thú cưng", "PK, IDENTITY"],
            ["2", "MA_KH", "NUMBER(10)", "Chủ sở hữu thú cưng", "FK -> KHACH_HANG"],
            ["3", "TEN_THU_CUNG", "NVARCHAR2(100)", "Tên thú cưng", "NOT NULL"],
            ["4", "LOAI", "VARCHAR2(20)", "DOG / CAT / OTHER", "CHECK"],
            ["5", "GIONG", "NVARCHAR2(100)", "Giống vật nuôi", "Cho phép NULL"],
            ["6", "NGAY_SINH", "DATE", "Ngày sinh (nếu biết)", "Cho phép NULL"],
            ["7", "CAN_NANG_KG", "NUMBER(5,2)", "Cân nặng gần nhất", "CHECK > 0"],
            ["8", "GHI_CHU_SUC_KHOE", "JSON", "Dị ứng, thuốc, tính cách, lưu ý", "Cho phép NULL"],
            ["9", "TRANG_THAI", "VARCHAR2(15)", "ACTIVE / INACTIVE", "CHECK"],
        ]),
        ("2.2.3. Bảng NHAN_VIEN", [
            ["1", "MA_NV", "NUMBER(10)", "Mã nhân viên", "PK, IDENTITY"],
            ["2", "HO_TEN", "NVARCHAR2(100)", "Họ tên nhân viên", "NOT NULL"],
            ["3", "SDT", "VARCHAR2(15)", "Liên hệ", "UNIQUE"],
            ["4", "VAI_TRO", "VARCHAR2(20)", "MANAGER/GROOMER/CARE/DRIVER", "CHECK"],
            ["5", "NGAY_VAO_LAM", "DATE", "Ngày nhận việc", "NOT NULL"],
            ["6", "TRANG_THAI", "VARCHAR2(15)", "ACTIVE / INACTIVE", "CHECK"],
        ]),
        ("2.2.4. Bảng DICH_VU", [
            ["1", "MA_DV", "NUMBER(10)", "Mã dịch vụ", "PK, IDENTITY"],
            ["2", "TEN_DV", "NVARCHAR2(120)", "Tên dịch vụ", "NOT NULL"],
            ["3", "NHOM_DV", "VARCHAR2(20)", "GROOMING/SPA/BOARDING/OTHER", "CHECK"],
            ["4", "DON_GIA", "NUMBER(12,2)", "Giá niêm yết VND", "CHECK >= 0"],
            ["5", "THOI_LUONG_PHUT", "NUMBER(5)", "Thời lượng ước tính", "CHECK > 0; nullable"],
            ["6", "MO_TA", "NVARCHAR2(500)", "Mô tả và lưu ý", "Cho phép NULL"],
            ["7", "MO_TA_VECTOR", "VECTOR(384, FLOAT32)", "Embedding mô tả phục vụ tìm kiếm ngữ nghĩa", "Cho phép NULL"],
            ["8", "TRANG_THAI", "VARCHAR2(15)", "ACTIVE / INACTIVE", "CHECK"],
        ]),
        ("2.2.5. Bảng XE_DICH_VU", [
            ["1", "MA_XE", "NUMBER(10)", "Mã phương tiện", "PK, IDENTITY"],
            ["2", "BIEN_SO", "VARCHAR2(20)", "Biển số xe", "NOT NULL, UNIQUE"],
            ["3", "TEN_XE", "NVARCHAR2(100)", "Tên/nhãn phương tiện", "Cho phép NULL"],
            ["4", "KHU_VUC", "NVARCHAR2(150)", "Khu vực phục vụ", "Cho phép NULL"],
            ["5", "TRANG_THAI", "VARCHAR2(20)", "AVAILABLE/MAINTENANCE/INACTIVE", "CHECK"],
        ]),
        ("2.2.6. Bảng PHONG_LUU_TRU", [
            ["1", "MA_PHONG", "NUMBER(10)", "Mã phòng", "PK, IDENTITY"],
            ["2", "MA_PHONG_HIEN_THI", "VARCHAR2(20)", "Mã phòng hiển thị", "NOT NULL, UNIQUE"],
            ["3", "LOAI_PHONG", "VARCHAR2(20)", "STANDARD / VIP", "CHECK"],
            ["4", "GIA_MOI_DEM", "NUMBER(12,2)", "Đơn giá theo đêm VND", "CHECK >= 0"],
            ["5", "SUC_CHUA", "NUMBER(3)", "Số lượng thú cưng tối đa", "CHECK > 0"],
            ["6", "TRANG_THAI", "VARCHAR2(20)", "AVAILABLE/MAINTENANCE/INACTIVE", "CHECK"],
        ]),
        ("2.2.7. Bảng DAT_LICH", [
            ["1", "MA_DAT_LICH", "NUMBER(10)", "Mã đặt lịch", "PK, IDENTITY"],
            ["2", "MA_THU_CUNG", "NUMBER(10)", "Thú cưng sử dụng dịch vụ", "FK -> THU_CUNG"],
            ["3", "MA_XE", "NUMBER(10)", "Xe phục vụ lưu động", "FK -> XE_DICH_VU; nullable"],
            ["4", "LOAI_LICH", "VARCHAR2(20)", "SPA / BOARDING", "CHECK"],
            ["5", "HINH_THUC", "VARCHAR2(20)", "AT_STORE / MOBILE", "CHECK"],
            ["6", "BAT_DAU", "TIMESTAMP", "Thời điểm bắt đầu", "NOT NULL"],
            ["7", "KET_THUC_DU_KIEN", "TIMESTAMP", "Thời điểm kết thúc dự kiến", "NOT NULL; > BAT_DAU"],
            ["8", "DIA_CHI_PHUC_VU", "NVARCHAR2(255)", "Địa chỉ phục vụ (bắt buộc nếu MOBILE)", "Cho phép NULL"],
            ["9", "TRANG_THAI", "VARCHAR2(20)", "PENDING/CONFIRMED/IN_PROGRESS/COMPLETED/CANCELLED", "CHECK"],
            ["10", "GHI_CHU", "NVARCHAR2(500)", "Yêu cầu bổ sung", "Cho phép NULL"],
        ]),
        ("2.2.8. Bảng CHI_TIET_DAT_LICH", [
            ["1", "MA_CT", "NUMBER(10)", "Mã dòng chi tiết", "PK, IDENTITY"],
            ["2", "MA_DAT_LICH", "NUMBER(10)", "Phiếu đặt lịch", "FK -> DAT_LICH"],
            ["3", "MA_DV", "NUMBER(10)", "Dịch vụ đăng ký", "FK -> DICH_VU"],
            ["4", "SO_LUONG", "NUMBER(5)", "Số lượng áp dụng", "CHECK > 0"],
            ["5", "DON_GIA_AP_DUNG", "NUMBER(12,2)", "Giá chốt tại thời điểm đặt", "CHECK >= 0"],
            ["6", "THANH_TIEN", "NUMBER(14,2)", "SO_LUONG * DON_GIA_AP_DUNG", "VIRTUAL COLUMN"],
        ]),
        ("2.2.9. Bảng DAT_LUU_TRU", [
            ["1", "MA_LUU_TRU", "NUMBER(10)", "Mã lượt lưu trú", "PK, IDENTITY"],
            ["2", "MA_DAT_LICH", "NUMBER(10)", "Lịch BOARDING tương ứng", "FK -> DAT_LICH, UNIQUE"],
            ["3", "MA_PHONG", "NUMBER(10)", "Phòng được phân", "FK -> PHONG_LUU_TRU"],
            ["4", "NHAN_PHONG", "TIMESTAMP", "Thời gian nhận dự kiến", "NOT NULL"],
            ["5", "TRA_PHONG", "TIMESTAMP", "Thời gian trả dự kiến", "NOT NULL; > NHAN_PHONG"],
            ["6", "GIA_MOI_DEM_AP_DUNG", "NUMBER(12,2)", "Giá theo đêm cố định lúc đặt", "CHECK >= 0"],
            ["7", "SO_DEM", "NUMBER(5)", "Số đêm tính phí", "CHECK > 0"],
            ["8", "HUONG_DAN_CHAM_SOC", "JSON", "Khẩu phần, lịch ăn, SĐT khẩn cấp", "Cho phép NULL"],
        ]),
        ("2.2.10. Bảng PHAN_CONG", [
            ["1", "MA_PHAN_CONG", "NUMBER(10)", "Mã phân công", "PK, IDENTITY"],
            ["2", "MA_DAT_LICH", "NUMBER(10)", "Lịch được xử lý", "FK -> DAT_LICH"],
            ["3", "MA_NV", "NUMBER(10)", "Nhân viên được giao", "FK -> NHAN_VIEN"],
            ["4", "VAI_TRO_TRONG_LICH", "VARCHAR2(20)", "GROOMER/CARE/DRIVER/SUPPORT", "CHECK"],
            ["5", "TRANG_THAI", "VARCHAR2(20)", "ASSIGNED/ACCEPTED/DONE/CANCELLED", "CHECK"],
            ["6", "GHI_CHU", "NVARCHAR2(255)", "Ghi chú thực hiện", "Cho phép NULL"],
        ]),
        ("2.2.11. Bảng HOA_DON", [
            ["1", "MA_HD", "NUMBER(10)", "Mã hóa đơn", "PK, IDENTITY"],
            ["2", "MA_DAT_LICH", "NUMBER(10)", "Lịch phát sinh hóa đơn", "FK -> DAT_LICH, UNIQUE"],
            ["3", "NGAY_LAP", "TIMESTAMP", "Ngày lập hóa đơn", "DEFAULT SYSTIMESTAMP"],
            ["4", "TIEN_DICH_VU", "NUMBER(14,2)", "Tiền dịch vụ theo phiên", "CHECK >= 0"],
            ["5", "TIEN_LUU_TRU", "NUMBER(14,2)", "Tiền phòng lưu trú", "CHECK >= 0"],
            ["6", "PHU_PHI", "NUMBER(14,2)", "Phụ phí được duyệt", "DEFAULT 0; CHECK >= 0"],
            ["7", "GIAM_GIA", "NUMBER(14,2)", "Giảm giá", "DEFAULT 0; CHECK >= 0"],
            ["8", "TONG_TIEN", "NUMBER(14,2)", "Tổng tiền phải thanh toán", "CHECK >= 0"],
            ["9", "TRANG_THAI", "VARCHAR2(20)", "UNPAID/PARTIAL/PAID/VOID", "CHECK"],
        ]),
        ("2.2.12. Bảng THANH_TOAN", [
            ["1", "MA_TT", "NUMBER(10)", "Mã giao dịch", "PK, IDENTITY"],
            ["2", "MA_HD", "NUMBER(10)", "Hóa đơn được thanh toán", "FK -> HOA_DON"],
            ["3", "SO_TIEN", "NUMBER(14,2)", "Số tiền thanh toán", "CHECK > 0"],
            ["4", "PHUONG_THUC", "VARCHAR2(20)", "CASH / TRANSFER / CARD", "CHECK"],
            ["5", "THOI_GIAN", "TIMESTAMP", "Thời gian giao dịch", "DEFAULT SYSTIMESTAMP"],
            ["6", "MA_GIAO_DICH", "VARCHAR2(100)", "Mã đối soát giao dịch", "UNIQUE; nullable"],
            ["7", "TRANG_THAI", "VARCHAR2(20)", "SUCCESS/PENDING/FAILED/REFUNDED", "CHECK"],
        ]),
        ("2.2.13. Bảng THIET_BI", [
            ["1", "MA_TB", "NUMBER(10)", "Mã định danh thiết bị", "PK, IDENTITY"],
            ["2", "TEN_TB", "NVARCHAR2(120)", "Tên thiết bị", "NOT NULL"],
            ["3", "LOAI_TB", "VARCHAR2(30)", "MAY_SAY, BON_TAM, MAY_CAT...", "NOT NULL"],
            ["4", "NGAY_MUA", "DATE", "Ngày mua thiết bị", "Cho phép NULL"],
            ["5", "TRANG_THAI", "VARCHAR2(20)", "SAN_SANG/BAO_TRI/HONG/NGUNG_SD", "CHECK"],
            ["6", "CHI_PHI_MUA", "NUMBER(14,2)", "Giá mua thiết bị (VND)", "CHECK >= 0"],
            ["7", "GHI_CHU", "NVARCHAR2(500)", "Ghi chú vận hành", "Cho phép NULL"],
        ]),
        ("2.2.14. Bảng NHAT_KY_CHAM_SOC", [
            ["1", "MA_NHAT_KY", "NUMBER(10)", "Mã nhật ký", "PK, IDENTITY"],
            ["2", "MA_DAT_LICH", "NUMBER(10)", "Lịch có phát sinh nhật ký", "FK -> DAT_LICH"],
            ["3", "MA_NV", "NUMBER(10)", "Người ghi nhận", "FK -> NHAN_VIEN"],
            ["4", "MA_TB", "NUMBER(10)", "Thiết bị liên quan (nếu có)", "FK -> THIET_BI; nullable"],
            ["5", "THOI_GIAN", "TIMESTAMP", "Thời điểm ghi nhận", "DEFAULT SYSTIMESTAMP"],
            ["6", "LOAI_GHI_NHAN", "VARCHAR2(20)", "CARE/HEALTH/INCIDENT/NOTE", "CHECK"],
            ["7", "NOI_DUNG", "NVARCHAR2(1000)", "Diễn biến và xử lý", "NOT NULL"],
            ["8", "CHI_TIET", "JSON", "Chỉ số hoặc mô tả linh hoạt", "Cho phép NULL"],
        ]),
        ("2.2.15. Bảng META_DATA_KHACH_HANG", [
            ["1", "META_DATA_KH_ID", "NUMBER(10)", "Định danh bản ghi metadata", "PK, IDENTITY"],
            ["2", "MA_KH", "NUMBER(10)", "Khách hàng tổng hợp", "FK -> KHACH_HANG, UNIQUE"],
            ["3", "META_DATA", "JSON", "Tổng chi trả, lịch sử theo tháng & dịch vụ", "NOT NULL"],
            ["4", "CAP_NHAT_LUC", "TIMESTAMP", "Thời điểm đồng bộ thống kê", "DEFAULT SYSTIMESTAMP"],
        ]),
        ("2.2.16. Bảng META_DATA_NHAN_VIEN", [
            ["1", "META_DATA_NV_ID", "NUMBER(10)", "Định danh bản ghi metadata", "PK, IDENTITY"],
            ["2", "MA_NV", "NUMBER(10)", "Nhân viên tổng hợp", "FK -> NHAN_VIEN, UNIQUE"],
            ["3", "META_DATA", "JSON", "Số đơn, giá trị đơn, hủy, kỷ luật theo tháng", "NOT NULL"],
            ["4", "CAP_NHAT_LUC", "TIMESTAMP", "Thời điểm đồng bộ thống kê", "DEFAULT SYSTIMESTAMP"],
        ]),
        ("2.2.17. Bảng META_DATA_THIET_BI", [
            ["1", "META_DATA_TB_ID", "NUMBER(10)", "Định danh bản ghi metadata", "PK, IDENTITY"],
            ["2", "MA_TB", "NUMBER(10)", "Thiết bị theo dõi", "FK -> THIET_BI, UNIQUE"],
            ["3", "META_DATA", "JSON", "Lịch sử sử dụng, hỏng hóc, sửa chữa theo tháng", "NOT NULL"],
            ["4", "CAP_NHAT_LUC", "TIMESTAMP", "Thời điểm đồng bộ thống kê", "DEFAULT SYSTIMESTAMP"],
        ]),
    ]
    for title, rows in tables_spec:
        add_heading_custom(doc, title, 3)
        add_table_data(doc, ["STT", "Tên cột / thuộc tính", "Kiểu dữ liệu", "Mô tả", "Ràng buộc"], rows)

    add_heading_custom(doc, "2.3. Thiết kế cấu trúc JSON, Property Graph và VECTOR", 2)
    add_bullet(doc, "Cấu trúc JSON: dùng cho THU_CUNG.GHI_CHU_SUC_KHOE (allergies, medications, temperament, specialNotes), DAT_LUU_TRU.HUONG_DAN_CHAM_SOC (feeding, emergencyContact), NHAT_KY_CHAM_SOC.CHI_TIET và 3 bảng META_DATA_* (thống nhất dùng mã 'SPA' và 'BOARDING').")
    add_bullet(doc, "Cấu trúc VECTOR: bổ sung cột MO_TA_VECTOR VECTOR(384, FLOAT32) trong bảng DICH_VU, lưu embedding từ mô hình paraphrase-multilingual-MiniLM-L12-v2 để hỗ trợ tìm kiếm ngữ nghĩa tiếng Việt thay cho tìm kiếm từ khóa cứng nhắc.")
    add_bullet(doc, "Cấu trúc Property Graph: khai báo PETCARE_GRAPH kết nối 5 bảng đỉnh (KHACH_HANG, THU_CUNG, DAT_LICH, NHAN_VIEN, DICH_VU) qua 4 loại cạnh (SO_HUU, DAT, THUC_HIEN, SU_DUNG).")
    doc.add_page_break()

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
    add_bullet(doc, "TRG_KIEM_TRA_DAT_LICH (Compound Trigger): Khối BEFORE EACH ROW kiểm tra lịch MOBILE bắt buộc có địa chỉ và xe khi xác nhận; khối AFTER STATEMENT truy vấn bảng DAT_LICH để phát hiện chồng lấn khung giờ (BAT_DAU < ket_thuc AND KET_THUC_DU_KIEN > bat_dau) mà không gặp lỗi ORA-04091 (mutating table).")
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

    # ==================== CHƯƠNG 5 ====================
    add_heading_custom(doc, "CHƯƠNG 5. VẬN HÀNH HỆ THỐNG", 1)
    add_heading_custom(doc, "5.1. Kịch bản vận hành hệ thống thực tế", 2)
    add_p(
        doc,
        "Bối cảnh: Sáng ngày 10/12/2026, chị Nguyễn Thị Lan đặt dịch vụ Tắm vệ sinh cơ bản (200.000 đ) và Cắt tỉa tạo kiểu (350.000 đ) theo hình thức di động (MOBILE) tại chung cư Vinhomes Grand Park cho bé Poodle tên Mít (hồ sơ JSON ghi nhận Mít dễ lo lắng khi nghe tiếng ồn lớn). Trước khi đặt, nhân viên tư vấn dùng tính năng AI Vector Search tìm gói spa phù hợp cho chó sợ tiếng ồn. Sau đó hệ thống tạo lịch trên Xe Spa Di Động 01, kiểm tra chống trùng xe bằng Trigger (thử đặt trùng khung giờ xe báo lỗi ORA-20004), phân công Groomer Trần Thị Thảo và Tài xế Lê Hoàng Phúc, ghi nhật ký chăm sóc JSON, xuất hóa đơn 550.000 đ và ghi nhận thanh toán 2 đợt (250.000 đ chuyển khoản + 300.000 đ tiền mặt).",
    )
    add_p(
        doc,
        "Song song đó, một khách hàng khác đặt lưu trú (BOARDING) cho bé Lucky từ 12/12 đến 14/12/2026 tại phòng VIP-01; hệ thống gọi PKG_VAN_HANH.SP_DAT_LUU_TRU để kiểm tra sức chứa phòng và lưu hướng dẫn khẩu phần ăn dạng JSON.",
    )

    add_heading_custom(doc, "5.2. Luồng xử lý nghiệp vụ và kiến trúc ứng dụng minh họa", 2)
    add_p(
        doc,
        "Kiến trúc 3 tầng: Giao diện Web / Electron Desktop App ↔ API Backend (Python FastAPI + SentenceTransformer + python-oracledb) ↔ CSDL Oracle Database 23ai (17 bảng, Compound Triggers, 3 Packages PL/SQL, JSON, VECTOR, PETCARE_GRAPH).",
    )
    add_bullet(doc, "Luồng 1 (Đặt lịch & Chống trùng): UI gửi POST /api/bookings → FastAPI gọi PKG_VAN_HANH.SP_TAO_DAT_LICH → Trigger TRG_KIEM_TRA_DAT_LICH kiểm tra địa chỉ MOBILE và xung đột khung giờ XE_DICH_VU.")
    add_bullet(doc, "Luồng 2 (Lập hóa đơn & Thanh toán): SP_LAP_HOA_DON tổng hợp tiền dịch vụ/lưu trú → SP_GHI_NHAN_THANH_TOAN thêm dòng THANH_TOAN → Trigger TRG_CAP_NHAT_HOA_DON_TT tự động chuyển trạng thái UNPAID → PARTIAL → PAID.")
    add_bullet(doc, "Luồng 3 (AI Vector Search & Báo cáo Graph): FastAPI mã hóa câu truy vấn tiếng Việt thành vector 384 chiều → Oracle 23ai tính VECTOR_DISTANCE(..., COSINE) trả về Top 3 dịch vụ phù hợp nhất.")

    add_heading_custom(doc, "5.3. Hình chụp giao diện thực hiện kịch bản", 2)
    add_screenshot(doc, "01_overview.png", "Hình 5.1. Màn hình Tổng quan KPI, Xe Spa Di Động và Phòng Lưu Trú kết nối Oracle 23ai.")
    add_screenshot(doc, "02_customers_pets.png", "Hình 5.2. Quản lý Khách hàng & Hồ sơ Thú cưng lưu ghi chú sức khỏe dạng JSON.")
    add_screenshot(doc, "03_bookings_dispatch.png", "Hình 5.3. Giao diện Đặt lịch, Phân công nhân viên, Gán phòng lưu trú và Nhật ký chăm sóc.")
    add_screenshot(doc, "04_vector_search.png", "Hình 5.4. Kết quả tìm kiếm ngữ nghĩa AI Vector Search với truy vấn 'gói spa cho chó sợ tiếng ồn lớn'.")
    add_screenshot(doc, "05_invoices_payment.png", "Hình 5.5. Bảng đối soát Hóa đơn & Thanh toán nhiều đợt (trạng thái tự động cập nhật PAID).")
    add_screenshot(doc, "06_reports_graph.png", "Hình 5.6. Báo cáo doanh thu Window Functions và truy vấn đồ thị PETCARE_GRAPH.")
    doc.add_page_break()

    # ==================== CHƯƠNG 6 ====================
    add_heading_custom(doc, "CHƯƠNG 6. KẾT LUẬN", 1)
    add_heading_custom(doc, "6.1. Kết quả đạt được", 2)
    add_bullet(doc, "Thiết kế và cài đặt thành công CSDL PetCare gồm 17 bảng trên Oracle Database 23ai, đảm bảo toàn vẹn dữ liệu và chạy lại hoàn toàn từ đầu.")
    add_bullet(doc, "Xây dựng đầy đủ View, Compound Trigger, INSTEAD OF Trigger và 3 Package PL/SQL xử lý nghiệp vụ kèm Exception và Window Functions.")
    add_bullet(doc, "Ứng dụng hiệu quả các công nghệ mới của Oracle 23ai: kiểu dữ liệu JSON, AI Vector Search (384 chiều, Cosine Distance) và SQL/PGQ Property Graph.")
    add_bullet(doc, "Xây dựng hoàn chỉnh ứng dụng minh họa (Web App + Electron Desktop App) thao tác trực tiếp trên CSDL và kiểm thử thành công kịch bản thực tế.")

    add_heading_custom(doc, "6.2. Những hướng triển khai cho tương lai", 2)
    add_bullet(doc, "Tích hợp cổng thanh toán trực tuyến (VNPay/MoMo) qua webhook tự động đối soát bảng THANH_TOAN.")
    add_bullet(doc, "Phát triển ứng dụng di động (Flutter) cho khách hàng theo dõi định vị xe Spa di động theo thời gian thực.")
    add_bullet(doc, "Xây dựng Vector Index (HNSW) trên Oracle 23ai khi danh mục dịch vụ và bài viết tư vấn thú cưng mở rộng quy mô lớn.")

    add_heading_custom(doc, "6.3. Đóng góp của từng thành viên", 2)
    add_table_data(
        doc,
        ["STT", "MSSV – Họ và tên", "Nhiệm vụ đảm nhận", "Tỷ lệ đóng góp"],
        [
            ["1", "23DH...... – Thành viên 1", "Phân tích nghiệp vụ, thiết kế ERD & 17 bảng, viết SQL/PL-SQL.", "....%"],
            ["2", "23DH...... – Thành viên 2", "Xây dựng API FastAPI, AI Vector Search & giao diện Web/Electron.", "....%"],
            ["3", "23DH...... – Thành viên 3", "Kiểm thử kịch bản, truy vấn JSON/Graph & hoàn thiện báo cáo.", "....%"],
        ],
    )

    add_heading_custom(doc, "TÀI LIỆU THAM KHẢO", 1)
    add_p(doc, "[1] Oracle Corporation, 'Oracle Database 23ai SQL Language Reference & JSON Developer's Guide', Oracle Documentation, 2024.")
    add_p(doc, "[2] Oracle Corporation, 'Oracle Database 23ai AI Vector Search User's Guide & Property Graph Developer's Guide', Oracle Documentation, 2024.")
    add_p(doc, "[3] ThS. Trần Anh Duy, 'Slide bài giảng & Hướng dẫn thực hiện đồ án học phần Các hệ quản trị cơ sở dữ liệu', Khoa CNTT – Trường Đại học Ngoại ngữ – Tin học TP.HCM (HUFLIT), 2026.")
    add_p(doc, "[4] python-oracledb Documentation, 'Connecting to Oracle Database & Working with Vector and JSON Types', https://python-oracledb.readthedocs.io/.")

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(OUT_PATH))
    print(f"[OK] Saved updated report to {OUT_PATH}")


if __name__ == "__main__":
    build()
