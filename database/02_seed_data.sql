-- ============================================================================
-- 02_seed_data.sql
-- Dữ liệu mẫu phong phú (nhiều tháng 09-11/2026) cho hệ thống PetCare (Oracle 23ai)
-- ============================================================================

-- 1. KHACH_HANG (10 khách hàng)
INSERT INTO KHACH_HANG (HO_TEN, SDT, EMAIL, DIA_CHI, TRANG_THAI)
VALUES (N'Nguyễn Thị Lan', '0901234567', 'lan.nguyen@example.com', N'Chung cư Vinhomes Grand Park, TP. Thủ Đức', 'ACTIVE');

INSERT INTO KHACH_HANG (HO_TEN, SDT, EMAIL, DIA_CHI, TRANG_THAI)
VALUES (N'Trần Minh Hoàng', '0912345678', 'hoang.tran@example.com', N'Khu đô thị Sala, TP. Thủ Đức', 'ACTIVE');

INSERT INTO KHACH_HANG (HO_TEN, SDT, EMAIL, DIA_CHI, TRANG_THAI)
VALUES (N'Lê Thu Hà', '0987654321', 'ha.le@example.com', N'Chung cư Masteri Thảo Điền, Quận 2', 'ACTIVE');

INSERT INTO KHACH_HANG (HO_TEN, SDT, EMAIL, DIA_CHI, TRANG_THAI)
VALUES (N'Phạm Quốc Bảo', '0933445566', 'bao.pham@example.com', N'Phú Mỹ Hưng, Quận 7', 'ACTIVE');

INSERT INTO KHACH_HANG (HO_TEN, SDT, EMAIL, DIA_CHI, TRANG_THAI)
VALUES (N'Đỗ Hải Yến', '0905112233', 'yen.do@example.com', N'Chung cư Sunrise City, Quận 7', 'ACTIVE');

INSERT INTO KHACH_HANG (HO_TEN, SDT, EMAIL, DIA_CHI, TRANG_THAI)
VALUES (N'Vũ Đức Mạnh', '0918223344', 'manh.vu@example.com', N'Vinhomes Central Park, Bình Thạnh', 'ACTIVE');

INSERT INTO KHACH_HANG (HO_TEN, SDT, EMAIL, DIA_CHI, TRANG_THAI)
VALUES (N'Huỳnh Ngọc Ánh', '0977334455', 'anh.huynh@example.com', N'Khu dân cư CityLand, Gò Vấp', 'ACTIVE');

INSERT INTO KHACH_HANG (HO_TEN, SDT, EMAIL, DIA_CHI, TRANG_THAI)
VALUES (N'Bùi Thanh Tùng', '0966445566', 'tung.bui@example.com', N'Chung cư Estella Heights, TP. Thủ Đức', 'ACTIVE');

INSERT INTO KHACH_HANG (HO_TEN, SDT, EMAIL, DIA_CHI, TRANG_THAI)
VALUES (N'Ngô Phương Thảo', '0944556677', 'thao.ngo@example.com', N'Phường 12, Quận 10', 'ACTIVE');

INSERT INTO KHACH_HANG (HO_TEN, SDT, EMAIL, DIA_CHI, TRANG_THAI)
VALUES (N'Lý Gia Huy', '0938667788', 'huy.ly@example.com', N'Chung cư Celadon City, Tân Phú', 'ACTIVE');

-- 2. THU_CUNG (12 thú cưng)
INSERT INTO THU_CUNG (MA_KH, TEN_THU_CUNG, LOAI, GIONG, NGAY_SINH, CAN_NANG_KG, GHI_CHU_SUC_KHOE, TRANG_THAI)
VALUES (
    1, N'Mít', 'DOG', N'Poodle Toy', DATE '2024-03-15', 4.50,
    JSON('{"allergies":["Hương liệu mạnh"],"medications":[],"temperament":"Dễ lo lắng khi sấy tiếng ồn lớn","specialNotes":"Cần báo chủ trước khi đổi sữa tắm","updatedAt":"2026-11-20T09:00:00+07:00"}'),
    'ACTIVE'
);

INSERT INTO THU_CUNG (MA_KH, TEN_THU_CUNG, LOAI, GIONG, NGAY_SINH, CAN_NANG_KG, GHI_CHU_SUC_KHOE, TRANG_THAI)
VALUES (
    1, N'Mochi', 'CAT', N'Mèo Anh Lông Ngắn', DATE '2023-08-10', 3.80,
    JSON('{"allergies":[],"medications":[],"temperament":"Hiền lành, thích chải lông nhẹ","specialNotes":"Không cắt móng quá sát","updatedAt":"2026-11-20T09:00:00+07:00"}'),
    'ACTIVE'
);

INSERT INTO THU_CUNG (MA_KH, TEN_THU_CUNG, LOAI, GIONG, NGAY_SINH, CAN_NANG_KG, GHI_CHU_SUC_KHOE, TRANG_THAI)
VALUES (
    2, N'Lucky', 'DOG', N'Corgi Pembroke', DATE '2022-11-05', 11.20,
    JSON('{"allergies":["Thịt bò"],"medications":[{"name":"Vitamin D3","note":"1 viên/ngày"}],"temperament":"Năng động, thân thiện","specialNotes":"Rụng lông nhiều vùng cổ","updatedAt":"2026-11-18T14:30:00+07:00"}'),
    'ACTIVE'
);

INSERT INTO THU_CUNG (MA_KH, TEN_THU_CUNG, LOAI, GIONG, NGAY_SINH, CAN_NANG_KG, GHI_CHU_SUC_KHOE, TRANG_THAI)
VALUES (
    3, N'Bông', 'CAT', N'Mèo Ba Tư', DATE '2024-01-20', 3.20,
    JSON('{"allergies":["Bụi phấn"],"medications":[],"temperament":"Nhút nhát với người lạ","specialNotes":"Cần vệ sinh mắt hàng ngày","updatedAt":"2026-11-15T10:00:00+07:00"}'),
    'ACTIVE'
);

INSERT INTO THU_CUNG (MA_KH, TEN_THU_CUNG, LOAI, GIONG, NGAY_SINH, CAN_NANG_KG, GHI_CHU_SUC_KHOE, TRANG_THAI)
VALUES (
    4, N'Rex', 'DOG', N'Golden Retriever', DATE '2021-06-12', 28.50,
    JSON('{"allergies":[],"medications":[],"temperament":"Rất hiền, thích nước","specialNotes":"Cần máy sấy công suất lớn","updatedAt":"2026-11-10T16:00:00+07:00"}'),
    'ACTIVE'
);

INSERT INTO THU_CUNG (MA_KH, TEN_THU_CUNG, LOAI, GIONG, NGAY_SINH, CAN_NANG_KG, GHI_CHU_SUC_KHOE, TRANG_THAI)
VALUES (
    5, N'Lu', 'DOG', N'Phốc Sóc (Pomeranian)', DATE '2023-05-08', 3.10,
    JSON('{"allergies":["Sữa tắm có cồn"],"medications":[],"temperament":"Hay sủa khi mới gặp người lạ","specialNotes":"Chải lông kỹ phần đuôi","updatedAt":"2026-10-12T08:30:00+07:00"}'),
    'ACTIVE'
);

INSERT INTO THU_CUNG (MA_KH, TEN_THU_CUNG, LOAI, GIONG, NGAY_SINH, CAN_NANG_KG, GHI_CHU_SUC_KHOE, TRANG_THAI)
VALUES (
    6, N'Bơ', 'CAT', N'Mèo Munchkin', DATE '2024-02-14', 2.90,
    JSON('{"allergies":[],"medications":[],"temperament":"Ngoan, thích ngủ trong lồng ấm","specialNotes":"Ăn hạt chia 2 bữa nhỏ","updatedAt":"2026-10-20T11:00:00+07:00"}'),
    'ACTIVE'
);

INSERT INTO THU_CUNG (MA_KH, TEN_THU_CUNG, LOAI, GIONG, NGAY_SINH, CAN_NANG_KG, GHI_CHU_SUC_KHOE, TRANG_THAI)
VALUES (
    7, N'Cà Phê', 'DOG', N'Shiba Inu', DATE '2022-09-01', 9.50,
    JSON('{"allergies":["Hương liệu mạnh"],"medications":[],"temperament":"Khá bướng bỉnh khi cắt móng","specialNotes":"Cần 2 nhân viên giữ nhẹ khi cắt móng","updatedAt":"2026-11-01T15:00:00+07:00"}'),
    'ACTIVE'
);

INSERT INTO THU_CUNG (MA_KH, TEN_THU_CUNG, LOAI, GIONG, NGAY_SINH, CAN_NANG_KG, GHI_CHU_SUC_KHOE, TRANG_THAI)
VALUES (
    8, N'Sữa', 'DOG', N'Samoyed', DATE '2021-12-25', 22.00,
    JSON('{"allergies":[],"medications":[],"temperament":"Vui vẻ, thích chạy nhảy","specialNotes":"Lông dày cần sấy khô hoàn toàn tránh nấm da","updatedAt":"2026-11-05T10:00:00+07:00"}'),
    'ACTIVE'
);

INSERT INTO THU_CUNG (MA_KH, TEN_THU_CUNG, LOAI, GIONG, NGAY_SINH, CAN_NANG_KG, GHI_CHU_SUC_KHOE, TRANG_THAI)
VALUES (
    9, N'Mun', 'CAT', N'Mèo Xiêm', DATE '2023-03-19', 3.60,
    JSON('{"allergies":["Cá ngừ"],"medications":[],"temperament":"Nhạy cảm với tiếng máy sấy","specialNotes":"Dùng máy sấy giảm âm","updatedAt":"2026-11-08T09:15:00+07:00"}'),
    'ACTIVE'
);

INSERT INTO THU_CUNG (MA_KH, TEN_THU_CUNG, LOAI, GIONG, NGAY_SINH, CAN_NANG_KG, GHI_CHU_SUC_KHOE, TRANG_THAI)
VALUES (
    10, N'Cacao', 'DOG', N'Poodle Standard', DATE '2022-04-30', 16.40,
    JSON('{"allergies":[],"medications":[{"name":"Canxi","note":"Sáng 1 viên"}],"temperament":"Thông minh, nghe lời","specialNotes":"Tỉa gọn lông tai","updatedAt":"2026-11-12T13:45:00+07:00"}'),
    'ACTIVE'
);

INSERT INTO THU_CUNG (MA_KH, TEN_THU_CUNG, LOAI, GIONG, NGAY_SINH, CAN_NANG_KG, GHI_CHU_SUC_KHOE, TRANG_THAI)
VALUES (
    2, N'Xoài', 'CAT', N'Mèo Ragdoll', DATE '2024-06-01', 4.10,
    JSON('{"allergies":[],"medications":[],"temperament":"Hiền, ít kêu","specialNotes":"Chải lông rối vùng bụng","updatedAt":"2026-11-19T17:00:00+07:00"}'),
    'ACTIVE'
);

-- 3. NHAN_VIEN (6 nhân viên)
INSERT INTO NHAN_VIEN (HO_TEN, SDT, VAI_TRO, NGAY_VAO_LAM, TRANG_THAI)
VALUES (N'Nguyễn Văn An', '0909111222', 'MANAGER', DATE '2025-01-10', 'ACTIVE');

INSERT INTO NHAN_VIEN (HO_TEN, SDT, VAI_TRO, NGAY_VAO_LAM, TRANG_THAI)
VALUES (N'Trần Thị Thảo', '0909333444', 'GROOMER', DATE '2025-03-01', 'ACTIVE');

INSERT INTO NHAN_VIEN (HO_TEN, SDT, VAI_TRO, NGAY_VAO_LAM, TRANG_THAI)
VALUES (N'Lê Hoàng Phúc', '0909555666', 'DRIVER', DATE '2025-04-15', 'ACTIVE');

INSERT INTO NHAN_VIEN (HO_TEN, SDT, VAI_TRO, NGAY_VAO_LAM, TRANG_THAI)
VALUES (N'Võ Ngọc Mai', '0909777888', 'CARE', DATE '2025-06-01', 'ACTIVE');

INSERT INTO NHAN_VIEN (HO_TEN, SDT, VAI_TRO, NGAY_VAO_LAM, TRANG_THAI)
VALUES (N'Đặng Minh Tuấn', '0909222333', 'GROOMER', DATE '2025-08-20', 'ACTIVE');

INSERT INTO NHAN_VIEN (HO_TEN, SDT, VAI_TRO, NGAY_VAO_LAM, TRANG_THAI)
VALUES (N'Phan Hải Đăng', '0909444555', 'DRIVER', DATE '2025-09-10', 'ACTIVE');

-- 4. DICH_VU (8 dịch vụ)
INSERT INTO DICH_VU (TEN_DV, NHOM_DV, DON_GIA, THOI_LUONG_PHUT, MO_TA, TRANG_THAI)
VALUES (N'Tắm vệ sinh cơ bản', 'SPA', 200000, 45, N'Tắm sữa tắm dịu nhẹ không hương liệu, vệ sinh tai, cắt móng, chải lông cho chó mèo.', 'ACTIVE');

INSERT INTO DICH_VU (TEN_DV, NHOM_DV, DON_GIA, THOI_LUONG_PHUT, MO_TA, TRANG_THAI)
VALUES (N'Cắt tỉa tạo kiểu Poodle & chó cảnh', 'GROOMING', 350000, 60, N'Cắt tỉa tạo kiểu thẩm mỹ theo yêu cầu chủ nuôi, bo tròn mặt, tỉa lông bàn chân.', 'ACTIVE');

INSERT INTO DICH_VU (TEN_DV, NHOM_DV, DON_GIA, THOI_LUONG_PHUT, MO_TA, TRANG_THAI)
VALUES (N'Spa thư giãn chống ồn cho thú cưng nhạy cảm', 'SPA', 420000, 75, N'Gói spa đặc biệt dùng máy sấy giảm âm yên tĩnh, tinh dầu thảo mộc tự nhiên dành cho chó mèo sợ tiếng ồn hoặc dễ lo lắng.', 'ACTIVE');

INSERT INTO DICH_VU (TEN_DV, NHOM_DV, DON_GIA, THOI_LUONG_PHUT, MO_TA, TRANG_THAI)
VALUES (N'Tắm trị liệu da nhạy cảm & dị ứng', 'SPA', 300000, 50, N'Sử dụng dầu tắm yến mạch hữu cơ không hóa chất, phù hợp thú cưng bị kích ứng da hoặc dị ứng hương liệu.', 'ACTIVE');

INSERT INTO DICH_VU (TEN_DV, NHOM_DV, DON_GIA, THOI_LUONG_PHUT, MO_TA, TRANG_THAI)
VALUES (N'Lưu trú khách sạn thú cưng theo đêm', 'BOARDING', 250000, NULL, N'Chăm sóc lưu trú phòng điều hòa riêng biệt, cho ăn theo khẩu phần chủ gửi và cập nhật nhật ký mỗi ngày.', 'ACTIVE');

INSERT INTO DICH_VU (TEN_DV, NHOM_DV, DON_GIA, THOI_LUONG_PHUT, MO_TA, TRANG_THAI)
VALUES (N'Gói gỡ lông rối & dưỡng mượt cho mèo lông dài', 'GROOMING', 320000, 65, N'Gỡ rối lông chuyên sâu bằng lược mềm và xịt dưỡng ẩm cho mèo Ba Tư, Ragdoll, Anh lông dài.', 'ACTIVE');

INSERT INTO DICH_VU (TEN_DV, NHOM_DV, DON_GIA, THOI_LUONG_PHUT, MO_TA, TRANG_THAI)
VALUES (N'Tắm khử mùi & vệ sinh tuyến hôi chó lớn', 'SPA', 380000, 70, N'Dành cho chó giống lớn như Golden, Samoyed, Alaska giúp làm sạch sâu lớp lông kép và khử mùi hiệu quả.', 'ACTIVE');

INSERT INTO DICH_VU (TEN_DV, NHOM_DV, DON_GIA, THOI_LUONG_PHUT, MO_TA, TRANG_THAI)
VALUES (N'Vệ sinh tai, cắt móng & cạo lông bàn chân nhanh', 'OTHER', 120000, 25, N'Dịch vụ chăm sóc nhanh vệ sinh cơ bản giúp thú cưng sạch sẽ, không trơn trượt khi chạy trên sàn gạch.', 'ACTIVE');

-- 5. XE_DICH_VU (4 xe)
INSERT INTO XE_DICH_VU (BIEN_SO, TEN_XE, KHU_VUC, TRANG_THAI)
VALUES ('51A-888.01', N'Xe Spa Di Động 01', N'TP. Thủ Đức - Quận 2', 'AVAILABLE');

INSERT INTO XE_DICH_VU (BIEN_SO, TEN_XE, KHU_VUC, TRANG_THAI)
VALUES ('51A-888.02', N'Xe Spa Di Động 02', N'Quận 7 - Phú Mỹ Hưng', 'AVAILABLE');

INSERT INTO XE_DICH_VU (BIEN_SO, TEN_XE, KHU_VUC, TRANG_THAI)
VALUES ('51A-888.03', N'Xe Spa Di Động 03', N'Trung tâm Quận 1 - Bình Thạnh', 'MAINTENANCE');

INSERT INTO XE_DICH_VU (BIEN_SO, TEN_XE, KHU_VUC, TRANG_THAI)
VALUES ('51A-888.04', N'Xe Spa Di Động 04', N'Gò Vấp - Tân Phú - Quận 10', 'AVAILABLE');

-- 6. PHONG_LUU_TRU (6 phòng)
INSERT INTO PHONG_LUU_TRU (MA_PHONG_HIEN_THI, LOAI_PHONG, GIA_MOI_DEM, SUC_CHUA, TRANG_THAI)
VALUES ('STD-01', 'STANDARD', 250000, 2, 'AVAILABLE');

INSERT INTO PHONG_LUU_TRU (MA_PHONG_HIEN_THI, LOAI_PHONG, GIA_MOI_DEM, SUC_CHUA, TRANG_THAI)
VALUES ('STD-02', 'STANDARD', 250000, 2, 'AVAILABLE');

INSERT INTO PHONG_LUU_TRU (MA_PHONG_HIEN_THI, LOAI_PHONG, GIA_MOI_DEM, SUC_CHUA, TRANG_THAI)
VALUES ('VIP-01', 'VIP', 450000, 1, 'AVAILABLE');

INSERT INTO PHONG_LUU_TRU (MA_PHONG_HIEN_THI, LOAI_PHONG, GIA_MOI_DEM, SUC_CHUA, TRANG_THAI)
VALUES ('VIP-02', 'VIP', 450000, 1, 'AVAILABLE');

INSERT INTO PHONG_LUU_TRU (MA_PHONG_HIEN_THI, LOAI_PHONG, GIA_MOI_DEM, SUC_CHUA, TRANG_THAI)
VALUES ('STD-03', 'STANDARD', 250000, 2, 'AVAILABLE');

INSERT INTO PHONG_LUU_TRU (MA_PHONG_HIEN_THI, LOAI_PHONG, GIA_MOI_DEM, SUC_CHUA, TRANG_THAI)
VALUES ('VIP-03', 'VIP', 480000, 2, 'MAINTENANCE');

-- 7. THIET_BI (5 thiết bị)
INSERT INTO THIET_BI (TEN_TB, LOAI_TB, NGAY_MUA, TRANG_THAI, CHI_PHI_MUA, GHI_CHU)
VALUES (N'Máy sấy giảm âm PetDryer Pro', 'MAY_SAY', DATE '2025-02-01', 'SAN_SANG', 6500000, N'Lắp trên Xe Spa Di Động 01');

INSERT INTO THIET_BI (TEN_TB, LOAI_TB, NGAY_MUA, TRANG_THAI, CHI_PHI_MUA, GHI_CHU)
VALUES (N'Bồn tắm sục Ozone Inox 304', 'BON_TAM', DATE '2025-01-15', 'SAN_SANG', 12000000, N'Sử dụng tại cơ sở');

INSERT INTO THIET_BI (TEN_TB, LOAI_TB, NGAY_MUA, TRANG_THAI, CHI_PHI_MUA, GHI_CHU)
VALUES (N'Tông đơ cắt tỉa không dây Wahl', 'MAY_CAT', DATE '2025-05-20', 'BAO_TRI', 3200000, N'Đang bảo dưỡng lưỡi cắt');

INSERT INTO THIET_BI (TEN_TB, LOAI_TB, NGAY_MUA, TRANG_THAI, CHI_PHI_MUA, GHI_CHU)
VALUES (N'Máy sấy đứng công suất lớn 2800W', 'MAY_SAY', DATE '2025-07-10', 'SAN_SANG', 5400000, N'Dùng cho chó giống lớn tại cơ sở');

INSERT INTO THIET_BI (TEN_TB, LOAI_TB, NGAY_MUA, TRANG_THAI, CHI_PHI_MUA, GHI_CHU)
VALUES (N'Bộ bàn nâng thủy lực Grooming', 'BAN_NANG', DATE '2025-03-18', 'SAN_SANG', 8900000, N'Phòng cắt tỉa số 01');

-- 8. DAT_LICH (12 lịch hẹn trải dài 09/2026, 10/2026, 11/2026, 12/2026)
-- Lịch 1 (11/2026 - COMPLETED)
INSERT INTO DAT_LICH (MA_THU_CUNG, MA_XE, LOAI_LICH, HINH_THUC, BAT_DAU, KET_THUC_DU_KIEN, DIA_CHI_PHUC_VU, TRANG_THAI, GHI_CHU)
VALUES (3, 1, 'SPA', 'MOBILE', TIMESTAMP '2026-11-10 09:00:00', TIMESTAMP '2026-11-10 10:30:00', N'Khu đô thị Sala, TP. Thủ Đức', 'COMPLETED', N'Tắm & cắt tỉa định kỳ cho Lucky');

-- Lịch 2 (11/2026 - COMPLETED - BOARDING)
INSERT INTO DAT_LICH (MA_THU_CUNG, MA_XE, LOAI_LICH, HINH_THUC, BAT_DAU, KET_THUC_DU_KIEN, DIA_CHI_PHUC_VU, TRANG_THAI, GHI_CHU)
VALUES (4, NULL, 'BOARDING', 'AT_STORE', TIMESTAMP '2026-11-12 09:00:00', TIMESTAMP '2026-11-14 10:00:00', NULL, 'COMPLETED', N'Gửi bé Bông 2 đêm cuối tuần');

-- Lịch 3 (11/2026 - COMPLETED)
INSERT INTO DAT_LICH (MA_THU_CUNG, MA_XE, LOAI_LICH, HINH_THUC, BAT_DAU, KET_THUC_DU_KIEN, DIA_CHI_PHUC_VU, TRANG_THAI, GHI_CHU)
VALUES (5, 2, 'SPA', 'MOBILE', TIMESTAMP '2026-11-18 14:00:00', TIMESTAMP '2026-11-18 15:30:00', N'Phú Mỹ Hưng, Quận 7', 'COMPLETED', N'Tắm vệ sinh cho Rex');

-- Lịch 4 (09/2026 - COMPLETED)
INSERT INTO DAT_LICH (MA_THU_CUNG, MA_XE, LOAI_LICH, HINH_THUC, BAT_DAU, KET_THUC_DU_KIEN, DIA_CHI_PHUC_VU, TRANG_THAI, GHI_CHU)
VALUES (1, 1, 'SPA', 'MOBILE', TIMESTAMP '2026-09-08 09:00:00', TIMESTAMP '2026-09-08 10:15:00', N'Vinhomes Grand Park, TP. Thủ Đức', 'COMPLETED', N'Gói spa chống ồn lần đầu cho Mít');

-- Lịch 5 (09/2026 - COMPLETED - BOARDING)
INSERT INTO DAT_LICH (MA_THU_CUNG, MA_XE, LOAI_LICH, HINH_THUC, BAT_DAU, KET_THUC_DU_KIEN, DIA_CHI_PHUC_VU, TRANG_THAI, GHI_CHU)
VALUES (7, NULL, 'BOARDING', 'AT_STORE', TIMESTAMP '2026-09-18 08:00:00', TIMESTAMP '2026-09-21 10:00:00', NULL, 'COMPLETED', N'Gửi bé Bơ 3 đêm khi chủ đi công tác');

-- Lịch 6 (10/2026 - COMPLETED)
INSERT INTO DAT_LICH (MA_THU_CUNG, MA_XE, LOAI_LICH, HINH_THUC, BAT_DAU, KET_THUC_DU_KIEN, DIA_CHI_PHUC_VU, TRANG_THAI, GHI_CHU)
VALUES (6, 2, 'SPA', 'MOBILE', TIMESTAMP '2026-10-05 10:00:00', TIMESTAMP '2026-10-05 11:30:00', N'Sunrise City, Quận 7', 'COMPLETED', N'Tắm trị liệu da nhạy cảm cho bé Lu');

-- Lịch 7 (10/2026 - COMPLETED)
INSERT INTO DAT_LICH (MA_THU_CUNG, MA_XE, LOAI_LICH, HINH_THUC, BAT_DAU, KET_THUC_DU_KIEN, DIA_CHI_PHUC_VU, TRANG_THAI, GHI_CHU)
VALUES (9, NULL, 'SPA', 'AT_STORE', TIMESTAMP '2026-10-14 13:30:00', TIMESTAMP '2026-10-14 15:00:00', NULL, 'COMPLETED', N'Tắm khử mùi cho Samoyed Sữa');

-- Lịch 8 (10/2026 - COMPLETED - BOARDING)
INSERT INTO DAT_LICH (MA_THU_CUNG, MA_XE, LOAI_LICH, HINH_THUC, BAT_DAU, KET_THUC_DU_KIEN, DIA_CHI_PHUC_VU, TRANG_THAI, GHI_CHU)
VALUES (11, NULL, 'BOARDING', 'AT_STORE', TIMESTAMP '2026-10-22 09:00:00', TIMESTAMP '2026-10-25 11:00:00', NULL, 'COMPLETED', N'Lưu trú VIP cho Cacao 3 đêm');

-- Lịch 9 (11/2026 - COMPLETED)
INSERT INTO DAT_LICH (MA_THU_CUNG, MA_XE, LOAI_LICH, HINH_THUC, BAT_DAU, KET_THUC_DU_KIEN, DIA_CHI_PHUC_VU, TRANG_THAI, GHI_CHU)
VALUES (12, 1, 'SPA', 'MOBILE', TIMESTAMP '2026-11-05 15:00:00', TIMESTAMP '2026-11-05 16:15:00', N'Khu đô thị Sala, TP. Thủ Đức', 'COMPLETED', N'Gỡ lông rối cho mèo Ragdoll Xoài');

-- Lịch 10 (11/2026 - COMPLETED)
INSERT INTO DAT_LICH (MA_THU_CUNG, MA_XE, LOAI_LICH, HINH_THUC, BAT_DAU, KET_THUC_DU_KIEN, DIA_CHI_PHUC_VU, TRANG_THAI, GHI_CHU)
VALUES (8, 4, 'SPA', 'MOBILE', TIMESTAMP '2026-11-20 09:00:00', TIMESTAMP '2026-11-20 10:30:00', N'CityLand, Gò Vấp', 'COMPLETED', N'Tắm & cắt móng cho Cà Phê');

-- Lịch 11 (11/2026 - CONFIRMED - Chờ phục vụ)
INSERT INTO DAT_LICH (MA_THU_CUNG, MA_XE, LOAI_LICH, HINH_THUC, BAT_DAU, KET_THUC_DU_KIEN, DIA_CHI_PHUC_VU, TRANG_THAI, GHI_CHU)
VALUES (10, 4, 'SPA', 'MOBILE', TIMESTAMP '2026-11-28 09:30:00', TIMESTAMP '2026-11-28 10:45:00', N'Phường 12, Quận 10', 'CONFIRMED', N'Spa chống ồn cho mèo Mun');

-- Lịch 12 (11/2026 - CANCELLED)
INSERT INTO DAT_LICH (MA_THU_CUNG, MA_XE, LOAI_LICH, HINH_THUC, BAT_DAU, KET_THUC_DU_KIEN, DIA_CHI_PHUC_VU, TRANG_THAI, GHI_CHU)
VALUES (2, NULL, 'SPA', 'AT_STORE', TIMESTAMP '2026-11-15 16:00:00', TIMESTAMP '2026-11-15 17:00:00', NULL, 'CANCELLED', N'Khách bận đột xuất xin dời lịch');

-- 9. CHI_TIET_DAT_LICH
INSERT INTO CHI_TIET_DAT_LICH (MA_DAT_LICH, MA_DV, SO_LUONG, DON_GIA_AP_DUNG) VALUES (1, 1, 1, 200000);
INSERT INTO CHI_TIET_DAT_LICH (MA_DAT_LICH, MA_DV, SO_LUONG, DON_GIA_AP_DUNG) VALUES (1, 2, 1, 350000);
INSERT INTO CHI_TIET_DAT_LICH (MA_DAT_LICH, MA_DV, SO_LUONG, DON_GIA_AP_DUNG) VALUES (3, 1, 1, 200000);
INSERT INTO CHI_TIET_DAT_LICH (MA_DAT_LICH, MA_DV, SO_LUONG, DON_GIA_AP_DUNG) VALUES (4, 3, 1, 420000);
INSERT INTO CHI_TIET_DAT_LICH (MA_DAT_LICH, MA_DV, SO_LUONG, DON_GIA_AP_DUNG) VALUES (6, 4, 1, 300000);
INSERT INTO CHI_TIET_DAT_LICH (MA_DAT_LICH, MA_DV, SO_LUONG, DON_GIA_AP_DUNG) VALUES (6, 8, 1, 120000);
INSERT INTO CHI_TIET_DAT_LICH (MA_DAT_LICH, MA_DV, SO_LUONG, DON_GIA_AP_DUNG) VALUES (7, 7, 1, 380000);
INSERT INTO CHI_TIET_DAT_LICH (MA_DAT_LICH, MA_DV, SO_LUONG, DON_GIA_AP_DUNG) VALUES (7, 2, 1, 350000);
INSERT INTO CHI_TIET_DAT_LICH (MA_DAT_LICH, MA_DV, SO_LUONG, DON_GIA_AP_DUNG) VALUES (9, 6, 1, 320000);
INSERT INTO CHI_TIET_DAT_LICH (MA_DAT_LICH, MA_DV, SO_LUONG, DON_GIA_AP_DUNG) VALUES (10, 1, 1, 200000);
INSERT INTO CHI_TIET_DAT_LICH (MA_DAT_LICH, MA_DV, SO_LUONG, DON_GIA_AP_DUNG) VALUES (10, 8, 1, 120000);
INSERT INTO CHI_TIET_DAT_LICH (MA_DAT_LICH, MA_DV, SO_LUONG, DON_GIA_AP_DUNG) VALUES (11, 3, 1, 420000);

-- 10. DAT_LUU_TRU (Cho các lịch BOARDING: 2, 5, 8)
INSERT INTO DAT_LUU_TRU (MA_DAT_LICH, MA_PHONG, NHAN_PHONG, TRA_PHONG, GIA_MOI_DEM_AP_DUNG, SO_DEM, HUONG_DAN_CHAM_SOC)
VALUES (
    2, 3, TIMESTAMP '2026-11-12 09:00:00', TIMESTAMP '2026-11-14 10:00:00', 450000, 2,
    JSON('{"feeding":{"times":["07:30","18:00"],"food":"Hạt Royal Canin Persian","amount":"70 g/bữa"},"emergencyContact":"0987654321","notes":"Lau mắt bằng nước muối sinh lý mỗi sáng"}')
);

INSERT INTO DAT_LUU_TRU (MA_DAT_LICH, MA_PHONG, NHAN_PHONG, TRA_PHONG, GIA_MOI_DEM_AP_DUNG, SO_DEM, HUONG_DAN_CHAM_SOC)
VALUES (
    5, 1, TIMESTAMP '2026-09-18 08:00:00', TIMESTAMP '2026-09-21 10:00:00', 250000, 3,
    JSON('{"feeding":{"times":["08:00","19:00"],"food":"Pate mèo & hạt khô","amount":"60 g/bữa"},"emergencyContact":"0918223344","notes":"Giữ phòng yên tĩnh"}')
);

INSERT INTO DAT_LUU_TRU (MA_DAT_LICH, MA_PHONG, NHAN_PHONG, TRA_PHONG, GIA_MOI_DEM_AP_DUNG, SO_DEM, HUONG_DAN_CHAM_SOC)
VALUES (
    8, 4, TIMESTAMP '2026-10-22 09:00:00', TIMESTAMP '2026-10-25 11:00:00', 450000, 3,
    JSON('{"feeding":{"times":["07:00","17:30"],"food":"Hạt SmartHeart Gold","amount":"150 g/bữa"},"emergencyContact":"0938667788","notes":"Cho uống bổ sung canxi buổi sáng"}')
);

-- 11. PHAN_CONG
INSERT INTO PHAN_CONG (MA_DAT_LICH, MA_NV, VAI_TRO_TRONG_LICH, TRANG_THAI, GHI_CHU) VALUES (1, 2, 'GROOMER', 'DONE', N'Hoàn thành đúng giờ');
INSERT INTO PHAN_CONG (MA_DAT_LICH, MA_NV, VAI_TRO_TRONG_LICH, TRANG_THAI, GHI_CHU) VALUES (1, 3, 'DRIVER', 'DONE', N'Di chuyển thuận lợi');
INSERT INTO PHAN_CONG (MA_DAT_LICH, MA_NV, VAI_TRO_TRONG_LICH, TRANG_THAI, GHI_CHU) VALUES (2, 4, 'CARE', 'DONE', N'Chăm sóc phòng VIP-01');
INSERT INTO PHAN_CONG (MA_DAT_LICH, MA_NV, VAI_TRO_TRONG_LICH, TRANG_THAI, GHI_CHU) VALUES (3, 2, 'GROOMER', 'DONE', N'Hoàn tất tắm cho Rex');
INSERT INTO PHAN_CONG (MA_DAT_LICH, MA_NV, VAI_TRO_TRONG_LICH, TRANG_THAI, GHI_CHU) VALUES (4, 2, 'GROOMER', 'DONE', N'Bé Mít hợp tác tốt');
INSERT INTO PHAN_CONG (MA_DAT_LICH, MA_NV, VAI_TRO_TRONG_LICH, TRANG_THAI, GHI_CHU) VALUES (4, 3, 'DRIVER', 'DONE', N'Đón trả đúng hẹn');
INSERT INTO PHAN_CONG (MA_DAT_LICH, MA_NV, VAI_TRO_TRONG_LICH, TRANG_THAI, GHI_CHU) VALUES (5, 4, 'CARE', 'DONE', N'Chăm sóc phòng STD-01');
INSERT INTO PHAN_CONG (MA_DAT_LICH, MA_NV, VAI_TRO_TRONG_LICH, TRANG_THAI, GHI_CHU) VALUES (6, 5, 'GROOMER', 'DONE', N'Tắm trị liệu da cho bé Lu');
INSERT INTO PHAN_CONG (MA_DAT_LICH, MA_NV, VAI_TRO_TRONG_LICH, TRANG_THAI, GHI_CHU) VALUES (7, 5, 'GROOMER', 'DONE', N'Tắm & sấy lông kép cho Samoyed');
INSERT INTO PHAN_CONG (MA_DAT_LICH, MA_NV, VAI_TRO_TRONG_LICH, TRANG_THAI, GHI_CHU) VALUES (8, 4, 'CARE', 'DONE', N'Chăm sóc phòng VIP-02');
INSERT INTO PHAN_CONG (MA_DAT_LICH, MA_NV, VAI_TRO_TRONG_LICH, TRANG_THAI, GHI_CHU) VALUES (9, 2, 'GROOMER', 'DONE', N'Gỡ lông rối mèo Ragdoll');
INSERT INTO PHAN_CONG (MA_DAT_LICH, MA_NV, VAI_TRO_TRONG_LICH, TRANG_THAI, GHI_CHU) VALUES (10, 5, 'GROOMER', 'DONE', N'Tắm & cắt móng cho Shiba Cà Phê');
INSERT INTO PHAN_CONG (MA_DAT_LICH, MA_NV, VAI_TRO_TRONG_LICH, TRANG_THAI, GHI_CHU) VALUES (10, 6, 'DRIVER', 'DONE', N'Lái Xe 04 khu vực Gò Vấp');
INSERT INTO PHAN_CONG (MA_DAT_LICH, MA_NV, VAI_TRO_TRONG_LICH, TRANG_THAI, GHI_CHU) VALUES (11, 2, 'GROOMER', 'ASSIGNED', N'Chuẩn bị máy sấy giảm âm');
INSERT INTO PHAN_CONG (MA_DAT_LICH, MA_NV, VAI_TRO_TRONG_LICH, TRANG_THAI, GHI_CHU) VALUES (11, 6, 'DRIVER', 'ASSIGNED', N'Phụ trách tuyến Quận 10');

-- 12. HOA_DON (10 hóa đơn cho các lịch 1..10 đã COMPLETED)
INSERT INTO HOA_DON (MA_DAT_LICH, NGAY_LAP, TIEN_DICH_VU, TIEN_LUU_TRU, PHU_PHI, GIAM_GIA, TONG_TIEN, TRANG_THAI)
VALUES (1, TIMESTAMP '2026-11-10 10:35:00', 550000, 0, 0, 0, 550000, 'PAID');

INSERT INTO HOA_DON (MA_DAT_LICH, NGAY_LAP, TIEN_DICH_VU, TIEN_LUU_TRU, PHU_PHI, GIAM_GIA, TONG_TIEN, TRANG_THAI)
VALUES (2, TIMESTAMP '2026-11-14 10:05:00', 0, 900000, 0, 50000, 850000, 'PAID');

INSERT INTO HOA_DON (MA_DAT_LICH, NGAY_LAP, TIEN_DICH_VU, TIEN_LUU_TRU, PHU_PHI, GIAM_GIA, TONG_TIEN, TRANG_THAI)
VALUES (3, TIMESTAMP '2026-11-18 15:35:00', 200000, 0, 0, 0, 200000, 'PAID');

INSERT INTO HOA_DON (MA_DAT_LICH, NGAY_LAP, TIEN_DICH_VU, TIEN_LUU_TRU, PHU_PHI, GIAM_GIA, TONG_TIEN, TRANG_THAI)
VALUES (4, TIMESTAMP '2026-09-08 10:20:00', 420000, 0, 0, 0, 420000, 'PAID');

INSERT INTO HOA_DON (MA_DAT_LICH, NGAY_LAP, TIEN_DICH_VU, TIEN_LUU_TRU, PHU_PHI, GIAM_GIA, TONG_TIEN, TRANG_THAI)
VALUES (5, TIMESTAMP '2026-09-21 10:15:00', 0, 750000, 50000, 0, 800000, 'PAID');

INSERT INTO HOA_DON (MA_DAT_LICH, NGAY_LAP, TIEN_DICH_VU, TIEN_LUU_TRU, PHU_PHI, GIAM_GIA, TONG_TIEN, TRANG_THAI)
VALUES (6, TIMESTAMP '2026-10-05 11:35:00', 420000, 0, 0, 20000, 400000, 'PAID');

INSERT INTO HOA_DON (MA_DAT_LICH, NGAY_LAP, TIEN_DICH_VU, TIEN_LUU_TRU, PHU_PHI, GIAM_GIA, TONG_TIEN, TRANG_THAI)
VALUES (7, TIMESTAMP '2026-10-14 15:10:00', 730000, 0, 0, 0, 730000, 'PAID');

INSERT INTO HOA_DON (MA_DAT_LICH, NGAY_LAP, TIEN_DICH_VU, TIEN_LUU_TRU, PHU_PHI, GIAM_GIA, TONG_TIEN, TRANG_THAI)
VALUES (8, TIMESTAMP '2026-10-25 11:10:00', 0, 1350000, 0, 100000, 1250000, 'PAID');

INSERT INTO HOA_DON (MA_DAT_LICH, NGAY_LAP, TIEN_DICH_VU, TIEN_LUU_TRU, PHU_PHI, GIAM_GIA, TONG_TIEN, TRANG_THAI)
VALUES (9, TIMESTAMP '2026-11-05 16:20:00', 320000, 0, 0, 0, 320000, 'PAID');

INSERT INTO HOA_DON (MA_DAT_LICH, NGAY_LAP, TIEN_DICH_VU, TIEN_LUU_TRU, PHU_PHI, GIAM_GIA, TONG_TIEN, TRANG_THAI)
VALUES (10, TIMESTAMP '2026-11-20 10:40:00', 320000, 0, 0, 0, 320000, 'PARTIAL');

-- 13. THANH_TOAN (Trải dài 09/2026, 10/2026, 11/2026)
INSERT INTO THANH_TOAN (MA_HD, SO_TIEN, PHUONG_THUC, THOI_GIAN, MA_GIAO_DICH, TRANG_THAI)
VALUES (1, 550000, 'TRANSFER', TIMESTAMP '2026-11-10 10:40:00', 'TXN-20261110-001', 'SUCCESS');

INSERT INTO THANH_TOAN (MA_HD, SO_TIEN, PHUONG_THUC, THOI_GIAN, MA_GIAO_DICH, TRANG_THAI)
VALUES (2, 850000, 'CARD', TIMESTAMP '2026-11-14 10:10:00', 'TXN-20261114-002', 'SUCCESS');

INSERT INTO THANH_TOAN (MA_HD, SO_TIEN, PHUONG_THUC, THOI_GIAN, MA_GIAO_DICH, TRANG_THAI)
VALUES (3, 200000, 'CASH', TIMESTAMP '2026-11-18 15:40:00', 'TXN-20261118-003', 'SUCCESS');

INSERT INTO THANH_TOAN (MA_HD, SO_TIEN, PHUONG_THUC, THOI_GIAN, MA_GIAO_DICH, TRANG_THAI)
VALUES (4, 420000, 'TRANSFER', TIMESTAMP '2026-09-08 10:25:00', 'TXN-20260908-004', 'SUCCESS');

INSERT INTO THANH_TOAN (MA_HD, SO_TIEN, PHUONG_THUC, THOI_GIAN, MA_GIAO_DICH, TRANG_THAI)
VALUES (5, 800000, 'CARD', TIMESTAMP '2026-09-21 10:20:00', 'TXN-20260921-005', 'SUCCESS');

INSERT INTO THANH_TOAN (MA_HD, SO_TIEN, PHUONG_THUC, THOI_GIAN, MA_GIAO_DICH, TRANG_THAI)
VALUES (6, 400000, 'TRANSFER', TIMESTAMP '2026-10-05 11:40:00', 'TXN-20261005-006', 'SUCCESS');

INSERT INTO THANH_TOAN (MA_HD, SO_TIEN, PHUONG_THUC, THOI_GIAN, MA_GIAO_DICH, TRANG_THAI)
VALUES (7, 730000, 'CASH', TIMESTAMP '2026-10-14 15:15:00', 'TXN-20261014-007', 'SUCCESS');

INSERT INTO THANH_TOAN (MA_HD, SO_TIEN, PHUONG_THUC, THOI_GIAN, MA_GIAO_DICH, TRANG_THAI)
VALUES (8, 1250000, 'TRANSFER', TIMESTAMP '2026-10-25 11:15:00', 'TXN-20261025-008', 'SUCCESS');

INSERT INTO THANH_TOAN (MA_HD, SO_TIEN, PHUONG_THUC, THOI_GIAN, MA_GIAO_DICH, TRANG_THAI)
VALUES (9, 320000, 'CASH', TIMESTAMP '2026-11-05 16:25:00', 'TXN-20261105-009', 'SUCCESS');

INSERT INTO THANH_TOAN (MA_HD, SO_TIEN, PHUONG_THUC, THOI_GIAN, MA_GIAO_DICH, TRANG_THAI)
VALUES (10, 150000, 'TRANSFER', TIMESTAMP '2026-11-20 10:45:00', 'TXN-20261120-010', 'SUCCESS');

-- 14. NHAT_KY_CHAM_SOC
INSERT INTO NHAT_KY_CHAM_SOC (MA_DAT_LICH, MA_NV, MA_TB, THOI_GIAN, LOAI_GHI_NHAN, NOI_DUNG, CHI_TIET)
VALUES (
    1, 2, 1, TIMESTAMP '2026-11-10 10:25:00', 'CARE',
    N'Hoàn tất tắm và cắt tỉa cho Lucky, dùng máy sấy giảm âm.',
    JSON('{"activity":"bathing_grooming","durationMinutes":85,"observations":["Hợp tác tốt","Không kích ứng da"],"attachments":[]}')
);

INSERT INTO NHAT_KY_CHAM_SOC (MA_DAT_LICH, MA_NV, MA_TB, THOI_GIAN, LOAI_GHI_NHAN, NOI_DUNG, CHI_TIET)
VALUES (
    2, 4, NULL, TIMESTAMP '2026-11-13 19:00:00', 'HEALTH',
    N'Bé Bông ăn hết khẩu phần tối và ngủ ngon.',
    JSON('{"activity":"boarding_check","mealConsumedPercent":100,"waterIntakeMl":180,"observations":["Bình tĩnh","Vui vẻ"]}')
);

INSERT INTO NHAT_KY_CHAM_SOC (MA_DAT_LICH, MA_NV, MA_TB, THOI_GIAN, LOAI_GHI_NHAN, NOI_DUNG, CHI_TIET)
VALUES (
    4, 2, 1, TIMESTAMP '2026-09-08 10:10:00', 'CARE',
    N'Bé Mít hơi run lúc đầu nhưng bình tĩnh khi bật máy sấy giảm âm.',
    JSON('{"activity":"anti_noise_spa","durationMinutes":70,"observations":["Giảm lo lắng","Lông mượt"]}')
);

INSERT INTO NHAT_KY_CHAM_SOC (MA_DAT_LICH, MA_NV, MA_TB, THOI_GIAN, LOAI_GHI_NHAN, NOI_DUNG, CHI_TIET)
VALUES (
    7, 5, 4, TIMESTAMP '2026-10-14 14:50:00', 'CARE',
    N'Sấy khô hoàn toàn lớp lông kép cho Samoyed Sữa bằng máy sấy 2800W.',
    JSON('{"activity":"deep_drying","durationMinutes":80,"observations":["Sạch mùi","Khô đều"]}')
);

-- 15. META_DATA_KHACH_HANG
INSERT INTO META_DATA_KHACH_HANG (MA_KH, META_DATA)
VALUES (
    1,
    JSON('{"schemaVersion":1,"totalPaidVnd":420000,"totalBookings":1,"monthlyHistory":[{"month":"2026-09","bookings":1,"services":[{"type":"SPA","count":1}]}]}')
);

INSERT INTO META_DATA_KHACH_HANG (MA_KH, META_DATA)
VALUES (
    2,
    JSON('{"schemaVersion":1,"totalPaidVnd":870000,"totalBookings":2,"monthlyHistory":[{"month":"2026-11","bookings":2,"services":[{"type":"SPA","count":2}]}]}')
);

INSERT INTO META_DATA_KHACH_HANG (MA_KH, META_DATA)
VALUES (
    3,
    JSON('{"schemaVersion":1,"totalPaidVnd":850000,"totalBookings":1,"monthlyHistory":[{"month":"2026-11","bookings":1,"services":[{"type":"BOARDING","count":1}]}]}')
);

-- 16. META_DATA_NHAN_VIEN
INSERT INTO META_DATA_NHAN_VIEN (MA_NV, META_DATA)
VALUES (
    2,
    JSON('{"schemaVersion":1,"totalAssignedOrders":5,"totalAssignedOrderValueVnd":1490000,"monthlyHistory":[{"month":"2026-09","orders":1,"cancelledOrders":0,"orderValueVnd":420000,"disciplinaryCount":0},{"month":"2026-11","orders":4,"cancelledOrders":0,"orderValueVnd":1070000,"disciplinaryCount":0}]}')
);

INSERT INTO META_DATA_NHAN_VIEN (MA_NV, META_DATA)
VALUES (
    5,
    JSON('{"schemaVersion":1,"totalAssignedOrders":3,"totalAssignedOrderValueVnd":1450000,"monthlyHistory":[{"month":"2026-10","orders":2,"cancelledOrders":0,"orderValueVnd":1130000,"disciplinaryCount":0},{"month":"2026-11","orders":1,"cancelledOrders":0,"orderValueVnd":320000,"disciplinaryCount":0}]}')
);

-- 17. META_DATA_THIET_BI
INSERT INTO META_DATA_THIET_BI (MA_TB, META_DATA)
VALUES (
    1,
    JSON('{"schemaVersion":1,"monthlyUsage":[{"month":"2026-09","processedOrders":6,"failureCount":0,"repairs":[]},{"month":"2026-11","processedOrders":12,"failureCount":0,"repairs":[]}]}')
);

COMMIT;
PROMPT [OK] Da nap du lieu mau phong phu thanh cong.
