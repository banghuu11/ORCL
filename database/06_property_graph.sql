-- ============================================================================
-- 06_property_graph.sql
-- Tạo và truy vấn Property Graph (SQL/PGQ) trên Oracle Database 23ai
-- ============================================================================

CREATE OR REPLACE PROPERTY GRAPH PETCARE_GRAPH
VERTEX TABLES (
    KHACH_HANG
        KEY (MA_KH)
        LABEL KHACH_HANG
        PROPERTIES (MA_KH, HO_TEN, SDT),
    THU_CUNG
        KEY (MA_THU_CUNG)
        LABEL THU_CUNG
        PROPERTIES (MA_THU_CUNG, TEN_THU_CUNG, LOAI, GIONG),
    DAT_LICH
        KEY (MA_DAT_LICH)
        LABEL DAT_LICH
        PROPERTIES (MA_DAT_LICH, LOAI_LICH, HINH_THUC, TRANG_THAI),
    NHAN_VIEN
        KEY (MA_NV)
        LABEL NHAN_VIEN
        PROPERTIES (MA_NV, HO_TEN, VAI_TRO),
    DICH_VU
        KEY (MA_DV)
        LABEL DICH_VU
        PROPERTIES (MA_DV, TEN_DV, NHOM_DV, DON_GIA)
)
EDGE TABLES (
    THU_CUNG AS SO_HUU
        KEY (MA_THU_CUNG)
        SOURCE KEY (MA_KH) REFERENCES KHACH_HANG(MA_KH)
        DESTINATION KEY (MA_THU_CUNG) REFERENCES THU_CUNG(MA_THU_CUNG)
        LABEL SO_HUU,
    DAT_LICH AS DAT
        KEY (MA_DAT_LICH)
        SOURCE KEY (MA_THU_CUNG) REFERENCES THU_CUNG(MA_THU_CUNG)
        DESTINATION KEY (MA_DAT_LICH) REFERENCES DAT_LICH(MA_DAT_LICH)
        LABEL DAT,
    PHAN_CONG AS THUC_HIEN
        KEY (MA_PHAN_CONG)
        SOURCE KEY (MA_NV) REFERENCES NHAN_VIEN(MA_NV)
        DESTINATION KEY (MA_DAT_LICH) REFERENCES DAT_LICH(MA_DAT_LICH)
        LABEL THUC_HIEN
        PROPERTIES (VAI_TRO_TRONG_LICH),
    CHI_TIET_DAT_LICH AS SU_DUNG
        KEY (MA_CT)
        SOURCE KEY (MA_DAT_LICH) REFERENCES DAT_LICH(MA_DAT_LICH)
        DESTINATION KEY (MA_DV) REFERENCES DICH_VU(MA_DV)
        LABEL SU_DUNG
        PROPERTIES (SO_LUONG, THANH_TIEN)
);

-- Truy vấn 1: Tìm chuỗi quan hệ Khách hàng -> Thú cưng -> Đặt lịch -> Nhân viên phụ trách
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
);

-- Truy vấn 2: Thống kê cặp Khách hàng - Dịch vụ đã sử dụng qua đồ thị
SELECT
    KHACH_HANG,
    TEN_DV,
    COUNT(*) AS SO_LAN_SU_DUNG
FROM GRAPH_TABLE ( PETCARE_GRAPH
    MATCH (kh IS KHACH_HANG) -[e1 IS SO_HUU]-> (tc IS THU_CUNG)
          -[e2 IS DAT]-> (dl IS DAT_LICH)
          -[e3 IS SU_DUNG]-> (dv IS DICH_VU)
    WHERE dl.TRANG_THAI <> 'CANCELLED'
    COLUMNS (
        kh.HO_TEN AS KHACH_HANG,
        dv.TEN_DV AS TEN_DV
    )
)
GROUP BY KHACH_HANG, TEN_DV
ORDER BY SO_LAN_SU_DUNG DESC;

PROMPT [OK] Da tao va truy van Property Graph PETCARE_GRAPH thanh cong.
