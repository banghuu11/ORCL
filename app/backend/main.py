"""
main.py - FastAPI Backend cho hệ thống PetCare kết nối Oracle Database 23ai.
"""
import json
import uuid
from contextlib import asynccontextmanager
from datetime import datetime
from pathlib import Path
from typing import Optional

import oracledb
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from db import get_connection, fetch_all, fetch_cursor
from vector_service import sync_service_vectors, search_services_by_vector
from auto_seed import ensure_database_seeded


@asynccontextmanager
async def lifespan(app: FastAPI):
    ensure_database_seeded()
    yield


app = FastAPI(title="PetCare Oracle 23ai API", version="1.0.0", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


# -------------------- Pydantic Schemas --------------------
class CustomerCreate(BaseModel):
    ho_ten: str
    sdt: str
    email: Optional[str] = None
    dia_chi: Optional[str] = None


class PetCreate(BaseModel):
    ma_kh: int
    ten_thu_cung: str
    loai: str
    giong: Optional[str] = None
    can_nang_kg: Optional[float] = None
    allergies: list[str] = []
    temperament: str = ""
    special_notes: str = ""


class BookingCreate(BaseModel):
    ma_thu_cung: int
    ma_xe: Optional[int] = None
    loai_lich: str = "SPA"
    hinh_thuc: str = "MOBILE"
    bat_dau: str
    ket_thuc: str
    dia_chi_phuc_vu: Optional[str] = None
    ghi_chu: Optional[str] = None
    service_ids: list[int] = []


class BoardingAssign(BaseModel):
    ma_dat_lich: int
    ma_phong: int
    nhan_phong: str
    tra_phong: str
    feeding_times: list[str] = ["07:30", "18:00"]
    food: str = "Thức ăn theo khẩu phần chủ gửi"
    amount: str = "80 g/bữa"
    emergency_contact: str = ""
    notes: str = ""


class StaffAssign(BaseModel):
    ma_nv: int
    vai_tro_trong_lich: str
    ghi_chu: Optional[str] = None


class CareLogCreate(BaseModel):
    ma_nv: int
    ma_tb: Optional[int] = None
    loai_ghi_nhan: str = "CARE"
    noi_dung: str
    activity: str = "bathing_grooming"
    duration_minutes: int = 45
    observations: list[str] = []


class InvoiceCreate(BaseModel):
    phu_phi: float = 0
    giam_gia: float = 0


class PaymentCreate(BaseModel):
    so_tien: float
    phuong_thuc: str = "TRANSFER"
    ma_giao_dich: Optional[str] = None


def _handle_ora_err(exc: Exception):
    raise HTTPException(status_code=400, detail=str(exc))


# -------------------- Endpoints --------------------
@app.get("/api/overview")
def get_overview():
    stats = fetch_all("""
        SELECT
            (SELECT COUNT(*) FROM KHACH_HANG WHERE TRANG_THAI = 'ACTIVE') AS TONG_KHACH_HANG,
            (SELECT COUNT(*) FROM THU_CUNG WHERE TRANG_THAI = 'ACTIVE') AS TONG_THU_CUNG,
            (SELECT COUNT(*) FROM DAT_LICH WHERE TRANG_THAI <> 'CANCELLED') AS TONG_LICH_HEN,
            (SELECT NVL(SUM(SO_TIEN), 0) FROM THANH_TOAN WHERE TRANG_THAI = 'SUCCESS') AS TONG_DOANH_THU
        FROM DUAL
    """)
    return stats[0] if stats else {}


@app.get("/api/customers")
def list_customers():
    return fetch_all("SELECT * FROM VW_KHACH_HANG ORDER BY MA_KH DESC")


@app.post("/api/customers")
def create_customer(payload: CustomerCreate):
    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                out_id = cur.var(oracledb.NUMBER)
                cur.execute(
                    """
                    INSERT INTO KHACH_HANG (HO_TEN, SDT, EMAIL, DIA_CHI)
                    VALUES (:ho_ten, :sdt, :email, :dia_chi)
                    RETURNING MA_KH INTO :out_id
                    """,
                    {
                        "ho_ten": payload.ho_ten,
                        "sdt": payload.sdt,
                        "email": payload.email,
                        "dia_chi": payload.dia_chi,
                        "out_id": out_id,
                    },
                )
                conn.commit()
                return {"ma_kh": int(out_id.getvalue()[0])}
    except Exception as exc:
        _handle_ora_err(exc)


@app.get("/api/pets")
def list_pets():
    return fetch_all("SELECT * FROM VW_THU_CUNG ORDER BY MA_THU_CUNG DESC")


@app.post("/api/pets")
def create_pet(payload: PetCreate):
    health_json = json.dumps(
        {
            "allergies": payload.allergies,
            "medications": [],
            "temperament": payload.temperament,
            "specialNotes": payload.special_notes,
            "updatedAt": datetime.now().isoformat(),
        },
        ensure_ascii=False,
    )
    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                out_id = cur.var(oracledb.NUMBER)
                cur.execute(
                    """
                    INSERT INTO THU_CUNG (MA_KH, TEN_THU_CUNG, LOAI, GIONG, CAN_NANG_KG, GHI_CHU_SUC_KHOE)
                    VALUES (:ma_kh, :ten, :loai, :giong, :can_nang, JSON(:health_json))
                    RETURNING MA_THU_CUNG INTO :out_id
                    """,
                    {
                        "ma_kh": payload.ma_kh,
                        "ten": payload.ten_thu_cung,
                        "loai": payload.loai,
                        "giong": payload.giong,
                        "can_nang": payload.can_nang_kg,
                        "health_json": health_json,
                        "out_id": out_id,
                    },
                )
                conn.commit()
                return {"ma_thu_cung": int(out_id.getvalue()[0])}
    except Exception as exc:
        _handle_ora_err(exc)


@app.get("/api/resources")
def list_resources():
    return {
        "services": fetch_all(
            "SELECT MA_DV, TEN_DV, NHOM_DV, DON_GIA, THOI_LUONG_PHUT, MO_TA, TRANG_THAI, "
            "CASE WHEN MO_TA_VECTOR IS NOT NULL THEN 1 ELSE 0 END AS HAS_VECTOR "
            "FROM DICH_VU ORDER BY MA_DV"
        ),
        "vehicles": fetch_all("SELECT * FROM XE_DICH_VU ORDER BY MA_XE"),
        "rooms": fetch_all("SELECT * FROM PHONG_LUU_TRU ORDER BY MA_PHONG"),
        "staff": fetch_all("SELECT * FROM NHAN_VIEN ORDER BY MA_NV"),
        "equipment": fetch_all("SELECT * FROM THIET_BI ORDER BY MA_TB"),
    }


@app.post("/api/services/sync-vectors")
def api_sync_vectors():
    try:
        count = sync_service_vectors()
        return {"updated_services": count}
    except Exception as exc:
        _handle_ora_err(exc)


@app.get("/api/services/vector-search")
def api_vector_search(q: str = Query(..., min_length=2), top_k: int = 3):
    try:
        results = search_services_by_vector(q, top_k=top_k)
        return {"query": q, "results": results}
    except Exception as exc:
        _handle_ora_err(exc)


@app.get("/api/bookings")
def list_bookings():
    return fetch_all("SELECT * FROM VW_DAT_LICH_TONG_HOP ORDER BY MA_DAT_LICH DESC")


@app.post("/api/bookings")
def create_booking(payload: BookingCreate):
    try:
        dt_start = datetime.fromisoformat(payload.bat_dau)
        dt_end = datetime.fromisoformat(payload.ket_thuc)
        with get_connection() as conn:
            with conn.cursor() as cur:
                out_id = cur.var(oracledb.NUMBER)
                cur.callproc(
                    "PKG_VAN_HANH.SP_TAO_DAT_LICH",
                    [
                        payload.ma_thu_cung,
                        payload.ma_xe,
                        payload.loai_lich,
                        payload.hinh_thuc,
                        dt_start,
                        dt_end,
                        payload.dia_chi_phuc_vu,
                        payload.ghi_chu,
                        out_id,
                    ],
                )
                ma_dat_lich = int(out_id.getvalue())

                for dv_id in payload.service_ids:
                    cur.execute(
                        """
                        INSERT INTO CHI_TIET_DAT_LICH (MA_DAT_LICH, MA_DV, SO_LUONG, DON_GIA_AP_DUNG)
                        SELECT :ma_dl, MA_DV, 1, DON_GIA
                        FROM DICH_VU WHERE MA_DV = :ma_dv
                        """,
                        {"ma_dl": ma_dat_lich, "ma_dv": dv_id},
                    )
                conn.commit()
                return {"ma_dat_lich": ma_dat_lich}
    except Exception as exc:
        _handle_ora_err(exc)


@app.post("/api/bookings/boarding")
def assign_boarding_room(payload: BoardingAssign):
    care_json = json.dumps(
        {
            "feeding": {
                "times": payload.feeding_times,
                "food": payload.food,
                "amount": payload.amount,
            },
            "emergencyContact": payload.emergency_contact,
            "notes": payload.notes,
        },
        ensure_ascii=False,
    )
    try:
        dt_in = datetime.fromisoformat(payload.nhan_phong)
        dt_out = datetime.fromisoformat(payload.tra_phong)
        with get_connection() as conn:
            with conn.cursor() as cur:
                out_id = cur.var(oracledb.NUMBER)
                cur.callproc(
                    "PKG_VAN_HANH.SP_DAT_LUU_TRU",
                    [
                        payload.ma_dat_lich,
                        payload.ma_phong,
                        dt_in,
                        dt_out,
                        care_json,
                        out_id,
                    ],
                )
                conn.commit()
                return {"ma_luu_tru": int(out_id.getvalue())}
    except Exception as exc:
        _handle_ora_err(exc)


@app.post("/api/bookings/{ma_dat_lich}/assign")
def assign_staff(ma_dat_lich: int, payload: StaffAssign):
    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                out_id = cur.var(oracledb.NUMBER)
                cur.callproc(
                    "PKG_NHAN_SU.SP_PHAN_CONG_NHAN_VIEN",
                    [
                        ma_dat_lich,
                        payload.ma_nv,
                        payload.vai_tro_trong_lich,
                        payload.ghi_chu,
                        out_id,
                    ],
                )
                conn.commit()
                return {"ma_phan_cong": int(out_id.getvalue())}
    except Exception as exc:
        _handle_ora_err(exc)


@app.post("/api/bookings/{ma_dat_lich}/care-log")
def add_care_log(ma_dat_lich: int, payload: CareLogCreate):
    chi_tiet_json = json.dumps(
        {
            "activity": payload.activity,
            "durationMinutes": payload.duration_minutes,
            "observations": payload.observations,
        },
        ensure_ascii=False,
    )
    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                out_id = cur.var(oracledb.NUMBER)
                cur.execute(
                    """
                    INSERT INTO NHAT_KY_CHAM_SOC (MA_DAT_LICH, MA_NV, MA_TB, LOAI_GHI_NHAN, NOI_DUNG, CHI_TIET)
                    VALUES (:dl, :nv, :tb, :loai, :nd, JSON(:ct))
                    RETURNING MA_NHAT_KY INTO :out_id
                    """,
                    {
                        "dl": ma_dat_lich,
                        "nv": payload.ma_nv,
                        "tb": payload.ma_tb,
                        "loai": payload.loai_ghi_nhan,
                        "nd": payload.noi_dung,
                        "ct": chi_tiet_json,
                        "out_id": out_id,
                    },
                )
                conn.commit()
                return {"ma_nhat_ky": int(out_id.getvalue()[0])}
    except Exception as exc:
        _handle_ora_err(exc)


@app.post("/api/bookings/{ma_dat_lich}/invoice")
def create_invoice(ma_dat_lich: int, payload: InvoiceCreate):
    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                out_id = cur.var(oracledb.NUMBER)
                cur.callproc(
                    "PKG_VAN_HANH.SP_LAP_HOA_DON",
                    [ma_dat_lich, payload.phu_phi, payload.giam_gia, out_id],
                )
                conn.commit()
                return {"ma_hd": int(out_id.getvalue())}
    except Exception as exc:
        _handle_ora_err(exc)


@app.get("/api/invoices")
def list_invoices():
    return fetch_all("SELECT * FROM VW_HOA_DON_DOI_SOAT ORDER BY MA_HD DESC")


@app.post("/api/invoices/{ma_hd}/pay")
def pay_invoice(ma_hd: int, payload: PaymentCreate):
    try:
        txn = payload.ma_giao_dich or f"TXN-{uuid.uuid4().hex[:10].upper()}"
        with get_connection() as conn:
            with conn.cursor() as cur:
                out_id = cur.var(oracledb.NUMBER)
                cur.callproc(
                    "PKG_VAN_HANH.SP_GHI_NHAN_THANH_TOAN",
                    [ma_hd, payload.so_tien, payload.phuong_thuc, txn, out_id],
                )
                conn.commit()
                return {"ma_tt": int(out_id.getvalue()), "ma_giao_dich": txn}
    except Exception as exc:
        _handle_ora_err(exc)


@app.get("/api/reports")
def get_reports():
    monthly_revenue = fetch_cursor("PKG_BAO_CAO.SP_THONG_KE_DOANH_THU_THANG")
    service_ranking = fetch_cursor("PKG_BAO_CAO.SP_XEP_HANG_DICH_VU")
    graph_relations = fetch_all("""
        SELECT *
        FROM GRAPH_TABLE ( PETCARE_GRAPH
            MATCH (kh IS KHACH_HANG) -[e1 IS SO_HUU]-> (tc IS THU_CUNG)
                  -[e2 IS DAT]-> (dl IS DAT_LICH)
                  <-[e3 IS THUC_HIEN]- (nv IS NHAN_VIEN)
            COLUMNS (
                kh.HO_TEN AS KHACH_HANG,
                tc.TEN_THU_CUNG AS THU_CUNG,
                dl.MA_DAT_LICH AS MA_LICH,
                dl.LOAI_LICH AS LOAI_LICH,
                nv.HO_TEN AS NHAN_VIEN,
                e3.VAI_TRO_TRONG_LICH AS VAI_TRO
            )
        )
        ORDER BY MA_LICH DESC
    """)
    allergy_pets = fetch_all("""
        SELECT
            tc.MA_THU_CUNG,
            tc.TEN_THU_CUNG,
            kh.HO_TEN AS CHU_NUOI,
            JSON_VALUE(tc.GHI_CHU_SUC_KHOE, '$.temperament') AS TINH_CACH,
            JSON_VALUE(tc.GHI_CHU_SUC_KHOE, '$.specialNotes') AS LUU_Y
        FROM THU_CUNG tc
        JOIN KHACH_HANG kh ON tc.MA_KH = kh.MA_KH
        WHERE tc.GHI_CHU_SUC_KHOE IS NOT NULL
        ORDER BY tc.MA_THU_CUNG
    """)
    return {
        "monthly_revenue": monthly_revenue,
        "service_ranking": service_ranking,
        "graph_relations": graph_relations,
        "allergy_pets": allergy_pets,
    }


frontend_dir = Path(__file__).resolve().parent.parent / "frontend"
if frontend_dir.exists():
    app.mount("/", StaticFiles(directory=str(frontend_dir), html=True), name="frontend")
