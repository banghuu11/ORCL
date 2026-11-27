# PetCare Desktop App (Electron + FastAPI + Oracle Database 23ai)

Ứng dụng Desktop độc lập bọc giao diện **PetCare** và tự động khởi chạy backend **FastAPI** kết nối **Oracle Database 23ai**.

## Cách chạy nhanh
1. Đảm bảo container Oracle 23ai đang chạy:
   ```bash
   docker start oracle-db
   ```
2. Khởi chạy PetCare Desktop App:
   ```bash
   cd /Users/huubang/.gemini/antigravity/scratch/petcare_oracle23ai/electron_app
   npm run start:local
   ```
   *(Hoặc chạy `npm install && npm start` nếu muốn cài `node_modules/electron` riêng trong thư mục này.)*
