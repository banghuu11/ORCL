"""
auto_seed.py - Tự động khởi tạo Schema, dữ liệu mẫu (Seed) và đồng bộ Vector
khi ứng dụng khởi động nếu Database chưa có bảng hoặc chưa có dữ liệu.
"""
import re
from pathlib import Path
from db import get_connection
from vector_service import sync_service_vectors

DB_DIR = Path(__file__).resolve().parent.parent.parent / "database"


def _split_sql_statements(sql_text: str) -> list[str]:
    """Tách script SQL*Plus thành từng câu lệnh SQL hoặc khối PL/SQL (kết thúc bằng / trên dòng riêng)."""
    lines = sql_text.splitlines()
    statements = []
    buf = []
    in_plsql = False

    plsql_start_re = re.compile(
        r"^\s*(CREATE\s+(OR\s+REPLACE\s+)?(TRIGGER|PACKAGE|PROCEDURE|FUNCTION)|DECLARE|BEGIN)\b",
        re.IGNORECASE,
    )

    for raw_line in lines:
        stripped = raw_line.strip()
        # Bỏ qua comment và lệnh SQL*Plus
        if stripped.startswith("--") or re.match(r"^(PROMPT|SET|WHENEVER|EXIT|@@)\b", stripped, re.IGNORECASE):
            continue
        if not buf and not stripped:
            continue

        if not buf and plsql_start_re.match(raw_line):
            in_plsql = True

        if stripped == "/":
            stmt = "\n".join(buf).strip()
            if stmt:
                statements.append(stmt)
            buf = []
            in_plsql = False
            continue

        if not in_plsql and stripped.endswith(";"):
            buf.append(raw_line[: raw_line.rfind(";")])
            stmt = "\n".join(buf).strip()
            if stmt:
                statements.append(stmt)
            buf = []
            continue

        buf.append(raw_line)

    leftover = "\n".join(buf).strip().rstrip(";")
    if leftover:
        statements.append(leftover)
    return statements


def _run_sql_file(conn, filename: str):
    path = DB_DIR / filename
    if not path.exists():
        return
    sql_text = path.read_text(encoding="utf-8")
    stmts = _split_sql_statements(sql_text)
    with conn.cursor() as cur:
        for stmt in stmts:
            if stmt.upper() == "COMMIT":
                conn.commit()
                continue
            cur.execute(stmt)
    conn.commit()
    print(f"[AutoSeed] Da thuc thi xong {filename} ({len(stmts)} lenh).")


def ensure_database_seeded():
    """Kiểm tra trạng thái DB khi startup; tự động tạo bảng, nạp seed và đồng bộ Vector nếu thiếu."""
    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT COUNT(*) FROM user_tables WHERE table_name = 'KHACH_HANG'")
                has_tables = cur.fetchone()[0] > 0

                if not has_tables:
                    print("[AutoSeed] Phat hien DB trong. Dang tu dong tao bang & nap du lieu mau...")
                    for fname in [
                        "01_schema_tables.sql",
                        "02_seed_data.sql",
                        "03_views_and_triggers.sql",
                        "04_plsql_packages.sql",
                        "06_property_graph.sql",
                    ]:
                        _run_sql_file(conn, fname)
                else:
                    cur.execute("SELECT COUNT(*) FROM KHACH_HANG")
                    row_count = cur.fetchone()[0]
                    if row_count == 0:
                        print("[AutoSeed] Bang KHACH_HANG dang rong. Dang tu dong nap 02_seed_data.sql...")
                        _run_sql_file(conn, "02_seed_data.sql")

                cur.execute(
                    "SELECT COUNT(*) FROM DICH_VU WHERE MO_TA_VECTOR IS NULL AND TRANG_THAI = 'ACTIVE'"
                )
                missing_vec = cur.fetchone()[0]

        if missing_vec > 0:
            print(f"[AutoSeed] Dang tu dong sinh Vector cho {missing_vec} dich vu...")
            sync_service_vectors()
            print("[AutoSeed] Da dong bo Vector hoan tat.")
    except Exception as exc:
        print(f"[AutoSeed] Canh bao khi tu dong seed DB: {exc}")
