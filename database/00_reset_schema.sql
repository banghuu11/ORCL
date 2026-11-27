-- ============================================================================
-- 00_reset_schema.sql
-- Dọn sạch toàn bộ đối tượng của hệ thống PetCare để chạy lại từ đầu
-- Hỗ trợ Oracle Database 23ai
-- ============================================================================

BEGIN
    EXECUTE IMMEDIATE 'DROP PROPERTY GRAPH PETCARE_GRAPH';
EXCEPTION
    WHEN OTHERS THEN NULL;
END;
/

BEGIN
    FOR rec IN (
        SELECT object_name, object_type
        FROM user_objects
        WHERE object_type IN ('PACKAGE', 'TRIGGER', 'VIEW', 'FUNCTION', 'PROCEDURE')
          AND (
              object_name LIKE 'PKG_%'
              OR object_name LIKE 'TRG_%'
              OR object_name LIKE 'VW_%'
              OR object_name LIKE 'SP_%'
              OR object_name LIKE 'FN_%'
          )
    ) LOOP
        BEGIN
            EXECUTE IMMEDIATE 'DROP ' || rec.object_type || ' ' || rec.object_name;
        EXCEPTION
            WHEN OTHERS THEN NULL;
        END;
    END LOOP;
END;
/

BEGIN
    FOR tbl IN (
        SELECT table_name
        FROM user_tables
        WHERE table_name IN (
            'META_DATA_THIET_BI',
            'META_DATA_NHAN_VIEN',
            'META_DATA_KHACH_HANG',
            'THIET_BI',
            'NHAT_KY_CHAM_SOC',
            'THANH_TOAN',
            'HOA_DON',
            'PHAN_CONG',
            'DAT_LUU_TRU',
            'CHI_TIET_DAT_LICH',
            'DAT_LICH',
            'PHONG_LUU_TRU',
            'XE_DICH_VU',
            'DICH_VU',
            'NHAN_VIEN',
            'THU_CUNG',
            'KHACH_HANG'
        )
    ) LOOP
        EXECUTE IMMEDIATE 'DROP TABLE ' || tbl.table_name || ' CASCADE CONSTRAINTS PURGE';
    END LOOP;
END;
/

PROMPT [OK] Da don sach schema PetCare.
