"""
db.py - Quản lý kết nối Oracle Database 23ai bằng thư viện python-oracledb.
"""
import os
import json
from datetime import datetime, date
import oracledb

ORACLE_USER = os.getenv("ORACLE_USER", "petcare")
ORACLE_PASSWORD = os.getenv("ORACLE_PASSWORD", "PetCare123")
ORACLE_DSN = os.getenv("ORACLE_DSN", "localhost:1521/FREEPDB1")


def get_connection() -> oracledb.Connection:
    """Tạo kết nối mới tới Oracle Database 23ai (Thin mode)."""
    return oracledb.connect(
        user=ORACLE_USER,
        password=ORACLE_PASSWORD,
        dsn=ORACLE_DSN,
    )


def _serialize_value(val):
    if isinstance(val, (datetime, date)):
        return val.isoformat()
    if isinstance(val, oracledb.LOB):
        raw = val.read()
        try:
            return json.loads(raw)
        except Exception:
            return raw
    return val


def fetch_all(sql: str, params: dict | list | None = None) -> list[dict]:
    """Thực thi câu lệnh SELECT và trả về danh sách dictionary."""
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(sql, params or {})
            cols = [col[0] for col in cur.description]
            rows = []
            for row in cur.fetchall():
                rows.append({cols[i]: _serialize_value(row[i]) for i in range(len(cols))})
            return rows


def fetch_cursor(proc_name: str) -> list[dict]:
    """Gọi Stored Procedure trả về SYS_REFCURSOR và chuyển thành danh sách dictionary."""
    with get_connection() as conn:
        with conn.cursor() as cur:
            ref_cur = conn.cursor()
            cur.callproc(proc_name, [ref_cur])
            cols = [col[0] for col in ref_cur.description]
            rows = []
            for row in ref_cur.fetchall():
                rows.append({cols[i]: _serialize_value(row[i]) for i in range(len(cols))})
            return rows
