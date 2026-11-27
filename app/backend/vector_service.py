"""
vector_service.py - Sinh embedding tiếng Việt bằng mô hình máy học
và lưu/truy vấn dữ liệu VECTOR trên Oracle Database 23ai.
"""
import array
from functools import lru_cache
from sentence_transformers import SentenceTransformer
from db import get_connection, fetch_all

MODEL_NAME = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"


@lru_cache(maxsize=1)
def get_model() -> SentenceTransformer:
    """Nạp mô hình SentenceTransformer (384 chiều, hỗ trợ đa ngôn ngữ/tiếng Việt)."""
    return SentenceTransformer(MODEL_NAME)


def encode_text(text: str) -> array.array:
    """Chuyển văn bản thành mảng FLOAT32 (384 chiều) chuẩn bị nạp vào Oracle VECTOR."""
    model = get_model()
    emb = model.encode(text, normalize_embeddings=True)
    return array.array("f", emb.tolist())


def sync_service_vectors() -> int:
    """Đọc toàn bộ DICH_VU, sinh Vector từ TEN_DV + MO_TA và cập nhật vào cột MO_TA_VECTOR."""
    services = fetch_all("SELECT MA_DV, TEN_DV, MO_TA FROM DICH_VU ORDER BY MA_DV")
    updated = 0
    with get_connection() as conn:
        with conn.cursor() as cur:
            for sv in services:
                text = f"{sv['TEN_DV']}. {sv['MO_TA'] or ''}".strip()
                vec = encode_text(text)
                cur.execute(
                    "UPDATE DICH_VU SET MO_TA_VECTOR = :vec WHERE MA_DV = :ma_dv",
                    {"vec": vec, "ma_dv": sv["MA_DV"]},
                )
                updated += 1
        conn.commit()
    return updated


def search_services_by_vector(query_text: str, top_k: int = 3) -> list[dict]:
    """Truy vấn ngữ nghĩa bằng hàm VECTOR_DISTANCE(..., COSINE) của Oracle 23ai."""
    qvec = encode_text(query_text)
    sql = """
        SELECT
            MA_DV,
            TEN_DV,
            NHOM_DV,
            DON_GIA,
            THOI_LUONG_PHUT,
            MO_TA,
            ROUND(1 - VECTOR_DISTANCE(MO_TA_VECTOR, :qvec, COSINE), 4) AS SIMILARITY_SCORE
        FROM DICH_VU
        WHERE MO_TA_VECTOR IS NOT NULL
          AND TRANG_THAI = 'ACTIVE'
        ORDER BY VECTOR_DISTANCE(MO_TA_VECTOR, :qvec, COSINE) ASC
        FETCH FIRST :top_k ROWS ONLY
    """
    return fetch_all(sql, {"qvec": qvec, "top_k": top_k})
