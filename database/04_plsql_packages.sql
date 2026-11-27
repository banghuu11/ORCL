-- ============================================================================
-- 04_plsql_packages.sql
-- 3 Packages (PKG_NHAN_SU, PKG_VAN_HANH, PKG_BAO_CAO) + Window Functions + Exception Handling
-- ============================================================================

-- ============================================================================
-- PACKAGE 1: PKG_NHAN_SU
-- ============================================================================
CREATE OR REPLACE PACKAGE PKG_NHAN_SU AS
    FUNCTION FN_KIEM_TRA_NV_RANH(
        p_ma_nv    IN NUMBER,
        p_bat_dau  IN TIMESTAMP,
        p_ket_thuc IN TIMESTAMP
    ) RETURN NUMBER;

    PROCEDURE SP_PHAN_CONG_NHAN_VIEN(
        p_ma_dat_lich  IN NUMBER,
        p_ma_nv        IN NUMBER,
        p_vai_tro_lich IN VARCHAR2,
        p_ghi_chu      IN NVARCHAR2 DEFAULT NULL,
        p_ma_pc_out    OUT NUMBER
    );
END PKG_NHAN_SU;
/

CREATE OR REPLACE PACKAGE BODY PKG_NHAN_SU AS
    FUNCTION FN_KIEM_TRA_NV_RANH(
        p_ma_nv    IN NUMBER,
        p_bat_dau  IN TIMESTAMP,
        p_ket_thuc IN TIMESTAMP
    ) RETURN NUMBER IS
        v_status   VARCHAR2(15);
        v_conflict NUMBER;
    BEGIN
        SELECT TRANG_THAI INTO v_status
        FROM NHAN_VIEN
        WHERE MA_NV = p_ma_nv;

        IF v_status <> 'ACTIVE' THEN
            RETURN 0;
        END IF;

        SELECT COUNT(*) INTO v_conflict
        FROM PHAN_CONG pc
        JOIN DAT_LICH dl ON pc.MA_DAT_LICH = dl.MA_DAT_LICH
        WHERE pc.MA_NV = p_ma_nv
          AND pc.TRANG_THAI IN ('ASSIGNED', 'ACCEPTED')
          AND dl.TRANG_THAI IN ('PENDING', 'CONFIRMED', 'IN_PROGRESS')
          AND dl.BAT_DAU < p_ket_thuc
          AND dl.KET_THUC_DU_KIEN > p_bat_dau;

        IF v_conflict > 0 THEN
            RETURN 0;
        END IF;
        RETURN 1;
    EXCEPTION
        WHEN NO_DATA_FOUND THEN
            RETURN 0;
    END FN_KIEM_TRA_NV_RANH;

    PROCEDURE SP_PHAN_CONG_NHAN_VIEN(
        p_ma_dat_lich  IN NUMBER,
        p_ma_nv        IN NUMBER,
        p_vai_tro_lich IN VARCHAR2,
        p_ghi_chu      IN NVARCHAR2 DEFAULT NULL,
        p_ma_pc_out    OUT NUMBER
    ) IS
        v_bat_dau   TIMESTAMP;
        v_ket_thuc  TIMESTAMP;
        v_dl_status VARCHAR2(20);
        v_nv_ranh   NUMBER;
    BEGIN
        SELECT BAT_DAU, KET_THUC_DU_KIEN, TRANG_THAI
        INTO v_bat_dau, v_ket_thuc, v_dl_status
        FROM DAT_LICH
        WHERE MA_DAT_LICH = p_ma_dat_lich;

        IF v_dl_status IN ('CANCELLED', 'COMPLETED') THEN
            RAISE_APPLICATION_ERROR(-20101, 'Khong the phan cong cho lich da hoan tat hoac da huy.');
        END IF;

        v_nv_ranh := FN_KIEM_TRA_NV_RANH(p_ma_nv, v_bat_dau, v_ket_thuc);
        IF v_nv_ranh = 0 THEN
            RAISE_APPLICATION_ERROR(-20102, 'Nhan vien khong ACTIVE hoac bi trung lich phan cong.');
        END IF;

        INSERT INTO PHAN_CONG (MA_DAT_LICH, MA_NV, VAI_TRO_TRONG_LICH, TRANG_THAI, GHI_CHU)
        VALUES (p_ma_dat_lich, p_ma_nv, p_vai_tro_lich, 'ASSIGNED', p_ghi_chu)
        RETURNING MA_PHAN_CONG INTO p_ma_pc_out;
    EXCEPTION
        WHEN NO_DATA_FOUND THEN
            RAISE_APPLICATION_ERROR(-20103, 'Khong tim thay ma dat lich hoac ma nhan vien.');
    END SP_PHAN_CONG_NHAN_VIEN;
END PKG_NHAN_SU;
/

-- ============================================================================
-- PACKAGE 2: PKG_VAN_HANH
-- ============================================================================
CREATE OR REPLACE PACKAGE PKG_VAN_HANH AS
    PROCEDURE SP_TAO_DAT_LICH(
        p_ma_thu_cung    IN NUMBER,
        p_ma_xe          IN NUMBER,
        p_loai_lich      IN VARCHAR2,
        p_hinh_thuc      IN VARCHAR2,
        p_bat_dau        IN TIMESTAMP,
        p_ket_thuc       IN TIMESTAMP,
        p_dia_chi        IN NVARCHAR2,
        p_ghi_chu        IN NVARCHAR2,
        p_ma_dat_lich    OUT NUMBER
    );

    PROCEDURE SP_DAT_LUU_TRU(
        p_ma_dat_lich    IN NUMBER,
        p_ma_phong       IN NUMBER,
        p_nhan_phong     IN TIMESTAMP,
        p_tra_phong      IN TIMESTAMP,
        p_huong_dan_json IN CLOB,
        p_ma_luu_tru     OUT NUMBER
    );

    PROCEDURE SP_LAP_HOA_DON(
        p_ma_dat_lich IN NUMBER,
        p_phu_phi     IN NUMBER DEFAULT 0,
        p_giam_gia    IN NUMBER DEFAULT 0,
        p_ma_hd       OUT NUMBER
    );

    PROCEDURE SP_GHI_NHAN_THANH_TOAN(
        p_ma_hd        IN NUMBER,
        p_so_tien      IN NUMBER,
        p_phuong_thuc  IN VARCHAR2,
        p_ma_giao_dich IN VARCHAR2,
        p_ma_tt        OUT NUMBER
    );

    PROCEDURE SP_HUY_DAT_LICH(
        p_ma_dat_lich IN NUMBER,
        p_ly_do       IN NVARCHAR2
    );
END PKG_VAN_HANH;
/

CREATE OR REPLACE PACKAGE BODY PKG_VAN_HANH AS
    PROCEDURE SP_TAO_DAT_LICH(
        p_ma_thu_cung    IN NUMBER,
        p_ma_xe          IN NUMBER,
        p_loai_lich      IN VARCHAR2,
        p_hinh_thuc      IN VARCHAR2,
        p_bat_dau        IN TIMESTAMP,
        p_ket_thuc       IN TIMESTAMP,
        p_dia_chi        IN NVARCHAR2,
        p_ghi_chu        IN NVARCHAR2,
        p_ma_dat_lich    OUT NUMBER
    ) IS
        v_tc_status VARCHAR2(15);
        v_init_stat VARCHAR2(20);
    BEGIN
        SELECT TRANG_THAI INTO v_tc_status
        FROM THU_CUNG
        WHERE MA_THU_CUNG = p_ma_thu_cung;

        IF v_tc_status <> 'ACTIVE' THEN
            RAISE_APPLICATION_ERROR(-20201, 'Ho so thu cung dang INACTIVE.');
        END IF;

        IF p_ma_xe IS NOT NULL THEN
            v_init_stat := 'CONFIRMED';
        ELSE
            v_init_stat := 'PENDING';
        END IF;

        INSERT INTO DAT_LICH (
            MA_THU_CUNG, MA_XE, LOAI_LICH, HINH_THUC,
            BAT_DAU, KET_THUC_DU_KIEN, DIA_CHI_PHUC_VU, TRANG_THAI, GHI_CHU
        ) VALUES (
            p_ma_thu_cung, p_ma_xe, p_loai_lich, p_hinh_thuc,
            p_bat_dau, p_ket_thuc, p_dia_chi, v_init_stat, p_ghi_chu
        )
        RETURNING MA_DAT_LICH INTO p_ma_dat_lich;
    EXCEPTION
        WHEN NO_DATA_FOUND THEN
            RAISE_APPLICATION_ERROR(-20202, 'Khong tim thay thu cung.');
    END SP_TAO_DAT_LICH;

    PROCEDURE SP_DAT_LUU_TRU(
        p_ma_dat_lich    IN NUMBER,
        p_ma_phong       IN NUMBER,
        p_nhan_phong     IN TIMESTAMP,
        p_tra_phong      IN TIMESTAMP,
        p_huong_dan_json IN CLOB,
        p_ma_luu_tru     OUT NUMBER
    ) IS
        v_loai_lich    VARCHAR2(20);
        v_phong_stat   VARCHAR2(20);
        v_suc_chua     NUMBER(3);
        v_gia_dem      NUMBER(12,2);
        v_dang_o       NUMBER;
        v_so_dem       NUMBER(5);
    BEGIN
        SELECT LOAI_LICH INTO v_loai_lich
        FROM DAT_LICH
        WHERE MA_DAT_LICH = p_ma_dat_lich;

        IF v_loai_lich <> 'BOARDING' THEN
            RAISE_APPLICATION_ERROR(-20210, 'Chi lich BOARDING moi duoc gan phong luu tru.');
        END IF;

        SELECT TRANG_THAI, SUC_CHUA, GIA_MOI_DEM
        INTO v_phong_stat, v_suc_chua, v_gia_dem
        FROM PHONG_LUU_TRU
        WHERE MA_PHONG = p_ma_phong;

        IF v_phong_stat <> 'AVAILABLE' THEN
            RAISE_APPLICATION_ERROR(-20211, 'Phong luu tru dang bao tri hoac ngung hoat dong.');
        END IF;

        -- Kiểm tra sức chứa đồng thời (R07)
        SELECT COUNT(*) INTO v_dang_o
        FROM DAT_LUU_TRU dlt
        JOIN DAT_LICH dl ON dlt.MA_DAT_LICH = dl.MA_DAT_LICH
        WHERE dlt.MA_PHONG = p_ma_phong
          AND dl.TRANG_THAI IN ('PENDING', 'CONFIRMED', 'IN_PROGRESS')
          AND dlt.NHAN_PHONG < p_tra_phong
          AND dlt.TRA_PHONG > p_nhan_phong;

        IF v_dang_o >= v_suc_chua THEN
            RAISE_APPLICATION_ERROR(-20212, 'Phong luu tru da het suc chua trong khoang thoi gian nay.');
        END IF;

        v_so_dem := GREATEST(1, CEIL(CAST(p_tra_phong AS DATE) - CAST(p_nhan_phong AS DATE)));

        INSERT INTO DAT_LUU_TRU (
            MA_DAT_LICH, MA_PHONG, NHAN_PHONG, TRA_PHONG,
            GIA_MOI_DEM_AP_DUNG, SO_DEM, HUONG_DAN_CHAM_SOC
        ) VALUES (
            p_ma_dat_lich, p_ma_phong, p_nhan_phong, p_tra_phong,
            v_gia_dem, v_so_dem, JSON(p_huong_dan_json)
        )
        RETURNING MA_LUU_TRU INTO p_ma_luu_tru;

        UPDATE DAT_LICH SET TRANG_THAI = 'CONFIRMED' WHERE MA_DAT_LICH = p_ma_dat_lich;
    EXCEPTION
        WHEN NO_DATA_FOUND THEN
            RAISE_APPLICATION_ERROR(-20213, 'Khong tim thay ma dat lich hoac phong luu tru.');
    END SP_DAT_LUU_TRU;

    PROCEDURE SP_LAP_HOA_DON(
        p_ma_dat_lich IN NUMBER,
        p_phu_phi     IN NUMBER DEFAULT 0,
        p_giam_gia    IN NUMBER DEFAULT 0,
        p_ma_hd       OUT NUMBER
    ) IS
        v_tien_dv   NUMBER(14,2) := 0;
        v_tien_lt   NUMBER(14,2) := 0;
        v_tong_tien NUMBER(14,2) := 0;
        v_dl_stat   VARCHAR2(20);
    BEGIN
        SELECT TRANG_THAI INTO v_dl_stat
        FROM DAT_LICH
        WHERE MA_DAT_LICH = p_ma_dat_lich;

        IF v_dl_stat = 'CANCELLED' THEN
            RAISE_APPLICATION_ERROR(-20220, 'Khong lap hoa don cho lich da huy.');
        END IF;

        SELECT NVL(SUM(THANH_TIEN), 0) INTO v_tien_dv
        FROM CHI_TIET_DAT_LICH
        WHERE MA_DAT_LICH = p_ma_dat_lich;

        SELECT NVL(SUM(SO_DEM * GIA_MOI_DEM_AP_DUNG), 0) INTO v_tien_lt
        FROM DAT_LUU_TRU
        WHERE MA_DAT_LICH = p_ma_dat_lich;

        v_tong_tien := GREATEST(0, v_tien_dv + v_tien_lt + NVL(p_phu_phi, 0) - NVL(p_giam_gia, 0));

        INSERT INTO HOA_DON (
            MA_DAT_LICH, TIEN_DICH_VU, TIEN_LUU_TRU,
            PHU_PHI, GIAM_GIA, TONG_TIEN, TRANG_THAI
        ) VALUES (
            p_ma_dat_lich, v_tien_dv, v_tien_lt,
            NVL(p_phu_phi, 0), NVL(p_giam_gia, 0), v_tong_tien, 'UNPAID'
        )
        RETURNING MA_HD INTO p_ma_hd;

        UPDATE DAT_LICH SET TRANG_THAI = 'COMPLETED' WHERE MA_DAT_LICH = p_ma_dat_lich;
    EXCEPTION
        WHEN DUP_VAL_ON_INDEX THEN
            RAISE_APPLICATION_ERROR(-20221, 'Dat lich nay da duoc lap hoa don truoc do.');
        WHEN NO_DATA_FOUND THEN
            RAISE_APPLICATION_ERROR(-20222, 'Khong tim thay ma dat lich.');
    END SP_LAP_HOA_DON;

    PROCEDURE SP_GHI_NHAN_THANH_TOAN(
        p_ma_hd        IN NUMBER,
        p_so_tien      IN NUMBER,
        p_phuong_thuc  IN VARCHAR2,
        p_ma_giao_dich IN VARCHAR2,
        p_ma_tt        OUT NUMBER
    ) IS
    BEGIN
        INSERT INTO THANH_TOAN (
            MA_HD, SO_TIEN, PHUONG_THUC, MA_GIAO_DICH, TRANG_THAI
        ) VALUES (
            p_ma_hd, p_so_tien, p_phuong_thuc, p_ma_giao_dich, 'SUCCESS'
        )
        RETURNING MA_TT INTO p_ma_tt;
    END SP_GHI_NHAN_THANH_TOAN;

    PROCEDURE SP_HUY_DAT_LICH(
        p_ma_dat_lich IN NUMBER,
        p_ly_do       IN NVARCHAR2
    ) IS
        v_stat VARCHAR2(20);
    BEGIN
        SELECT TRANG_THAI INTO v_stat
        FROM DAT_LICH
        WHERE MA_DAT_LICH = p_ma_dat_lich;

        IF v_stat = 'COMPLETED' THEN
            RAISE_APPLICATION_ERROR(-20230, 'Khong the huy lich da hoan tat.');
        END IF;

        UPDATE DAT_LICH
        SET TRANG_THAI = 'CANCELLED',
            GHI_CHU = SUBSTR(NVL(GHI_CHU, N'') || N' | Huy: ' || p_ly_do, 1, 500)
        WHERE MA_DAT_LICH = p_ma_dat_lich;

        UPDATE PHAN_CONG
        SET TRANG_THAI = 'CANCELLED'
        WHERE MA_DAT_LICH = p_ma_dat_lich AND TRANG_THAI IN ('ASSIGNED', 'ACCEPTED');
    END SP_HUY_DAT_LICH;
END PKG_VAN_HANH;
/

-- ============================================================================
-- PACKAGE 3: PKG_BAO_CAO (Sử dụng Window Functions)
-- ============================================================================
CREATE OR REPLACE PACKAGE PKG_BAO_CAO AS
    PROCEDURE SP_THONG_KE_DOANH_THU_THANG(p_cursor OUT SYS_REFCURSOR);
    PROCEDURE SP_XEP_HANG_DICH_VU(p_cursor OUT SYS_REFCURSOR);
END PKG_BAO_CAO;
/

CREATE OR REPLACE PACKAGE BODY PKG_BAO_CAO AS
    PROCEDURE SP_THONG_KE_DOANH_THU_THANG(p_cursor OUT SYS_REFCURSOR) IS
    BEGIN
        OPEN p_cursor FOR
            WITH doanh_thu_thang AS (
                SELECT
                    TO_CHAR(tt.THOI_GIAN, 'YYYY-MM') AS THANG,
                    COUNT(DISTINCT hd.MA_HD) AS SO_HOA_DON,
                    SUM(tt.SO_TIEN) AS DOANH_THU
                FROM THANH_TOAN tt
                JOIN HOA_DON hd ON tt.MA_HD = hd.MA_HD
                WHERE tt.TRANG_THAI = 'SUCCESS'
                  AND hd.TRANG_THAI <> 'VOID'
                GROUP BY TO_CHAR(tt.THOI_GIAN, 'YYYY-MM')
            )
            SELECT
                THANG,
                SO_HOA_DON,
                DOANH_THU,
                SUM(DOANH_THU) OVER (ORDER BY THANG) AS DOANH_THU_LUY_KE,
                LAG(DOANH_THU, 1, 0) OVER (ORDER BY THANG) AS DOANH_THU_THANG_TRUOC,
                RANK() OVER (ORDER BY DOANH_THU DESC) AS XEP_HANG_THANG
            FROM doanh_thu_thang
            ORDER BY THANG;
    END SP_THONG_KE_DOANH_THU_THANG;

    PROCEDURE SP_XEP_HANG_DICH_VU(p_cursor OUT SYS_REFCURSOR) IS
    BEGIN
        OPEN p_cursor FOR
            WITH dv_stats AS (
                SELECT
                    dv.MA_DV,
                    dv.TEN_DV,
                    dv.NHOM_DV,
                    NVL(SUM(ct.SO_LUONG), 0) AS TONG_LUOT,
                    NVL(SUM(ct.THANH_TIEN), 0) AS TONG_DOANH_THU
                FROM DICH_VU dv
                LEFT JOIN CHI_TIET_DAT_LICH ct ON dv.MA_DV = ct.MA_DV
                LEFT JOIN DAT_LICH dl ON ct.MA_DAT_LICH = dl.MA_DAT_LICH
                     AND dl.TRANG_THAI <> 'CANCELLED'
                GROUP BY dv.MA_DV, dv.TEN_DV, dv.NHOM_DV
            )
            SELECT
                MA_DV,
                TEN_DV,
                NHOM_DV,
                TONG_LUOT,
                TONG_DOANH_THU,
                DENSE_RANK() OVER (ORDER BY TONG_DOANH_THU DESC) AS HANG_DOANH_THU,
                ROUND(RATIO_TO_REPORT(TONG_DOANH_THU) OVER () * 100, 2) AS TY_TRONG_PHAN_TRAM
            FROM dv_stats
            ORDER BY HANG_DOANH_THU, MA_DV;
    END SP_XEP_HANG_DICH_VU;
END PKG_BAO_CAO;
/

PROMPT [OK] Da tao 3 Packages PL/SQL thanh cong.
