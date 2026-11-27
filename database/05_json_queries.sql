-- ============================================================================
-- 05_json_queries.sql
-- Các câu truy vấn dữ liệu JSON trên Oracle Database 23ai
-- ============================================================================

-- 1. Truy vấn JSON_VALUE: Lấy tính cách và lưu ý đặc biệt của từng thú cưng
SELECT
    tc.MA_THU_CUNG,
    tc.TEN_THU_CUNG,
    tc.GIONG,
    JSON_VALUE(tc.GHI_CHU_SUC_KHOE, '$.temperament') AS TINH_CACH,
    JSON_VALUE(tc.GHI_CHU_SUC_KHOE, '$.specialNotes') AS LUU_Y_DAC_BIET
FROM THU_CUNG tc
WHERE tc.GHI_CHU_SUC_KHOE IS NOT NULL;

-- 2. Truy vấn JSON_EXISTS: Tìm các thú cưng có dị ứng với "Hương liệu mạnh"
SELECT
    tc.MA_THU_CUNG,
    tc.TEN_THU_CUNG,
    kh.HO_TEN AS CHU_NUOI
FROM THU_CUNG tc
JOIN KHACH_HANG kh ON tc.MA_KH = kh.MA_KH
WHERE JSON_EXISTS(tc.GHI_CHU_SUC_KHOE, '$.allergies?(@ == "Hương liệu mạnh")');

-- 3. Truy vấn JSON_TABLE: Trích xuất lịch sử sử dụng dịch vụ theo tháng từ META_DATA_KHACH_HANG
SELECT
    kh.HO_TEN,
    jt.THANG,
    jt.SO_LUOT_DAT,
    jt.LOAI_DV,
    jt.SO_LAN
FROM META_DATA_KHACH_HANG mdkh
JOIN KHACH_HANG kh ON mdkh.MA_KH = kh.MA_KH,
JSON_TABLE(
    mdkh.META_DATA,
    '$.monthlyHistory[*]'
    COLUMNS (
        THANG        VARCHAR2(10) PATH '$.month',
        SO_LUOT_DAT  NUMBER       PATH '$.bookings',
        NESTED PATH '$.services[*]'
        COLUMNS (
            LOAI_DV  VARCHAR2(20) PATH '$.type',
            SO_LAN   NUMBER       PATH '$.count'
        )
    )
) jt;

-- 4. Truy vấn JSON_VALUE trên nhật ký chăm sóc và hướng dẫn lưu trú
SELECT
    dlt.MA_LUU_TRU,
    tc.TEN_THU_CUNG,
    JSON_VALUE(dlt.HUONG_DAN_CHAM_SOC, '$.feeding.food') AS THUC_AN,
    JSON_VALUE(dlt.HUONG_DAN_CHAM_SOC, '$.feeding.amount') AS KHAU_PHAN,
    JSON_VALUE(dlt.HUONG_DAN_CHAM_SOC, '$.emergencyContact') AS SDT_KHAN_CAP
FROM DAT_LUU_TRU dlt
JOIN DAT_LICH dl ON dlt.MA_DAT_LICH = dl.MA_DAT_LICH
JOIN THU_CUNG tc ON dl.MA_THU_CUNG = tc.MA_THU_CUNG;

PROMPT [OK] Da thuc thi cac truy van JSON mau.
