-- ============================================================================
-- 03_views_and_triggers.sql
-- View và Trigger (Compound Trigger + INSTEAD OF Trigger) cho PetCare
-- ============================================================================

-- 1. Các View cơ bản & View tổng hợp (Bài tập online số 02)
CREATE OR REPLACE VIEW VW_KHACH_HANG AS
SELECT MA_KH, HO_TEN, SDT, EMAIL, DIA_CHI, NGAY_TAO, TRANG_THAI
FROM KHACH_HANG;

CREATE OR REPLACE VIEW VW_THU_CUNG AS
SELECT
    tc.MA_THU_CUNG,
    tc.MA_KH,
    kh.HO_TEN AS TEN_CHU_NUOI,
    kh.SDT AS SDT_CHU_NUOI,
    tc.TEN_THU_CUNG,
    tc.LOAI,
    tc.GIONG,
    tc.CAN_NANG_KG,
    tc.GHI_CHU_SUC_KHOE,
    tc.TRANG_THAI
FROM THU_CUNG tc
JOIN KHACH_HANG kh ON tc.MA_KH = kh.MA_KH;

CREATE OR REPLACE VIEW VW_DAT_LICH_TONG_HOP AS
SELECT
    dl.MA_DAT_LICH,
    dl.MA_THU_CUNG,
    tc.TEN_THU_CUNG,
    kh.MA_KH,
    kh.HO_TEN AS TEN_KHACH_HANG,
    dl.MA_XE,
    xe.BIEN_SO,
    dl.LOAI_LICH,
    dl.HINH_THUC,
    dl.BAT_DAU,
    dl.KET_THUC_DU_KIEN,
    dl.DIA_CHI_PHUC_VU,
    dl.TRANG_THAI,
    dl.GHI_CHU
FROM DAT_LICH dl
JOIN THU_CUNG tc ON dl.MA_THU_CUNG = tc.MA_THU_CUNG
JOIN KHACH_HANG kh ON tc.MA_KH = kh.MA_KH
LEFT JOIN XE_DICH_VU xe ON dl.MA_XE = xe.MA_XE;

CREATE OR REPLACE VIEW VW_HOA_DON_DOI_SOAT AS
SELECT
    hd.MA_HD,
    hd.MA_DAT_LICH,
    dl.LOAI_LICH,
    kh.HO_TEN AS TEN_KHACH_HANG,
    tc.TEN_THU_CUNG,
    hd.NGAY_LAP,
    hd.TIEN_DICH_VU,
    hd.TIEN_LUU_TRU,
    hd.PHU_PHI,
    hd.GIAM_GIA,
    hd.TONG_TIEN,
    NVL((
        SELECT SUM(tt.SO_TIEN)
        FROM THANH_TOAN tt
        WHERE tt.MA_HD = hd.MA_HD AND tt.TRANG_THAI = 'SUCCESS'
    ), 0) AS DA_THANH_TOAN,
    hd.TRANG_THAI
FROM HOA_DON hd
JOIN DAT_LICH dl ON hd.MA_DAT_LICH = dl.MA_DAT_LICH
JOIN THU_CUNG tc ON dl.MA_THU_CUNG = tc.MA_THU_CUNG
JOIN KHACH_HANG kh ON tc.MA_KH = kh.MA_KH;

-- 2. Trigger 1 (Compound Trigger): Kiểm tra quy tắc đặt lịch & chống trùng xe (R05, R06)
CREATE OR REPLACE TRIGGER TRG_KIEM_TRA_DAT_LICH
FOR INSERT OR UPDATE ON DAT_LICH
COMPOUND TRIGGER
    TYPE t_lich_rec IS RECORD (
        ma_dat_lich NUMBER(10),
        ma_xe       NUMBER(10),
        bat_dau     TIMESTAMP,
        ket_thuc    TIMESTAMP,
        trang_thai  VARCHAR2(20),
        hinh_thuc   VARCHAR2(20),
        dia_chi     NVARCHAR2(255)
    );
    TYPE t_lich_tab IS TABLE OF t_lich_rec INDEX BY PLS_INTEGER;
    g_rows t_lich_tab;

    BEFORE EACH ROW IS
        v_idx PLS_INTEGER;
    BEGIN
        -- Kiểm tra R05 & R06 cơ bản trên từng dòng
        IF :NEW.HINH_THUC = 'MOBILE' AND (:NEW.DIA_CHI_PHUC_VU IS NULL OR LENGTH(TRIM(:NEW.DIA_CHI_PHUC_VU)) = 0) THEN
            RAISE_APPLICATION_ERROR(-20001, 'Lich phuc vu MOBILE bat buoc phai co DIA_CHI_PHUC_VU.');
        END IF;

        IF :NEW.HINH_THUC = 'MOBILE' AND :NEW.TRANG_THAI IN ('CONFIRMED', 'IN_PROGRESS') AND :NEW.MA_XE IS NULL THEN
            RAISE_APPLICATION_ERROR(-20002, 'Lich MOBILE da xac nhan bat buoc phai duoc phan cong XE_DICH_VU.');
        END IF;

        v_idx := g_rows.COUNT + 1;
        g_rows(v_idx).ma_dat_lich := :NEW.MA_DAT_LICH;
        g_rows(v_idx).ma_xe       := :NEW.MA_XE;
        g_rows(v_idx).bat_dau     := :NEW.BAT_DAU;
        g_rows(v_idx).ket_thuc    := :NEW.KET_THUC_DU_KIEN;
        g_rows(v_idx).trang_thai  := :NEW.TRANG_THAI;
        g_rows(v_idx).hinh_thuc   := :NEW.HINH_THUC;
        g_rows(v_idx).dia_chi     := :NEW.DIA_CHI_PHUC_VU;
    END BEFORE EACH ROW;

    AFTER STATEMENT IS
        v_xe_status VARCHAR2(20);
        v_conflict  NUMBER;
    BEGIN
        FOR i IN 1 .. g_rows.COUNT LOOP
            IF g_rows(i).ma_xe IS NOT NULL AND g_rows(i).trang_thai IN ('CONFIRMED', 'IN_PROGRESS') THEN
                SELECT TRANG_THAI INTO v_xe_status
                FROM XE_DICH_VU
                WHERE MA_XE = g_rows(i).ma_xe;

                IF v_xe_status <> 'AVAILABLE' THEN
                    RAISE_APPLICATION_ERROR(-20003, 'Xe dich vu duoc chon hien khong o trang thai AVAILABLE.');
                END IF;

                SELECT COUNT(*) INTO v_conflict
                FROM DAT_LICH dl
                WHERE dl.MA_XE = g_rows(i).ma_xe
                  AND dl.MA_DAT_LICH <> g_rows(i).ma_dat_lich
                  AND dl.TRANG_THAI IN ('CONFIRMED', 'IN_PROGRESS')
                  AND dl.BAT_DAU < g_rows(i).ket_thuc
                  AND dl.KET_THUC_DU_KIEN > g_rows(i).bat_dau;

                IF v_conflict > 0 THEN
                    RAISE_APPLICATION_ERROR(-20004, 'Xe dich vu bi trung khung gio voi mot lich khac da xac nhan.');
                END IF;
            END IF;
        END LOOP;
    END AFTER STATEMENT;
END TRG_KIEM_TRA_DAT_LICH;
/

-- 3. Trigger 2 (Compound Trigger): Kiểm tra tổng thanh toán & tự động cập nhật trạng thái HOA_DON (R10)
CREATE OR REPLACE TRIGGER TRG_CAP_NHAT_HOA_DON_TT
FOR INSERT OR UPDATE OR DELETE ON THANH_TOAN
COMPOUND TRIGGER
    TYPE t_hd_set IS TABLE OF NUMBER(10) INDEX BY PLS_INTEGER;
    g_ma_hd_list t_hd_set;

    AFTER EACH ROW IS
        v_idx PLS_INTEGER := g_ma_hd_list.COUNT + 1;
    BEGIN
        IF INSERTING OR UPDATING THEN
            g_ma_hd_list(v_idx) := :NEW.MA_HD;
        ELSIF DELETING THEN
            g_ma_hd_list(v_idx) := :OLD.MA_HD;
        END IF;
    END AFTER EACH ROW;

    AFTER STATEMENT IS
        v_tong_tien   NUMBER(14,2);
        v_da_thu      NUMBER(14,2);
        v_hd_status   VARCHAR2(20);
        v_new_status  VARCHAR2(20);
    BEGIN
        FOR i IN 1 .. g_ma_hd_list.COUNT LOOP
            SELECT TONG_TIEN, TRANG_THAI
            INTO v_tong_tien, v_hd_status
            FROM HOA_DON
            WHERE MA_HD = g_ma_hd_list(i);

            IF v_hd_status = 'VOID' THEN
                RAISE_APPLICATION_ERROR(-20010, 'Khong the thao tac thanh toan tren hoa don da huy (VOID).');
            END IF;

            SELECT NVL(SUM(SO_TIEN), 0)
            INTO v_da_thu
            FROM THANH_TOAN
            WHERE MA_HD = g_ma_hd_list(i)
              AND TRANG_THAI = 'SUCCESS';

            IF v_da_thu > v_tong_tien THEN
                RAISE_APPLICATION_ERROR(-20011, 'Tong so tien thanh toan thanh cong vuot qua TONG_TIEN cua hoa don.');
            END IF;

            IF v_da_thu = 0 THEN
                v_new_status := 'UNPAID';
            ELSIF v_da_thu < v_tong_tien THEN
                v_new_status := 'PARTIAL';
            ELSE
                v_new_status := 'PAID';
            END IF;

            UPDATE HOA_DON
            SET TRANG_THAI = v_new_status
            WHERE MA_HD = g_ma_hd_list(i);
        END LOOP;
    END AFTER STATEMENT;
END TRG_CAP_NHAT_HOA_DON_TT;
/

-- 4. Trigger 3 (INSTEAD OF INSERT trên View): Cho phép chèn lịch trực tiếp qua View tổng hợp
CREATE OR REPLACE TRIGGER TRG_INSTEAD_OF_INSERT_LICH
INSTEAD OF INSERT ON VW_DAT_LICH_TONG_HOP
FOR EACH ROW
BEGIN
    INSERT INTO DAT_LICH (
        MA_THU_CUNG, MA_XE, LOAI_LICH, HINH_THUC,
        BAT_DAU, KET_THUC_DU_KIEN, DIA_CHI_PHUC_VU, TRANG_THAI, GHI_CHU
    ) VALUES (
        :NEW.MA_THU_CUNG,
        :NEW.MA_XE,
        NVL(:NEW.LOAI_LICH, 'SPA'),
        NVL(:NEW.HINH_THUC, 'AT_STORE'),
        :NEW.BAT_DAU,
        :NEW.KET_THUC_DU_KIEN,
        :NEW.DIA_CHI_PHUC_VU,
        NVL(:NEW.TRANG_THAI, 'PENDING'),
        :NEW.GHI_CHU
    );
END TRG_INSTEAD_OF_INSERT_LICH;
/

PROMPT [OK] Da tao Views va Triggers thanh cong.
