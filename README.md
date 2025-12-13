# Project #2 — Vastopolis Epidemic 🦠

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Course](https://img.shields.io/badge/Course-Data_Processing-green)
![School](https://img.shields.io/badge/School-UET_VNU-red)

**Môn học:** Lập trình xử lý dữ liệu (INT3404E)  
**Học kỳ:** 1, 2025–2026  
**Trường:** Đại học Công nghệ, ĐHQG Hà Nội (UET-VNU)

---

## 📌 Thông tin Nhóm 2.4

| Thành viên | MSSV | Vai trò chính |
|------------|------|---------------|
| **Đinh Mạnh Cường** | _Điền MSSV_ | Xử lý dữ liệu, QA, Trực quan hóa |
| **Trịnh Minh Đức** | _Điền MSSV_ | Phân tích số liệu, Viết báo cáo |
| **Dương Đức Minh** | _Điền MSSV_ | Chuẩn hóa dữ liệu, Slide thuyết trình |

**Phạm vi dữ liệu phân công:**
- **Thời gian:** 12/05/2011 – 15/05/2011 (4 ngày)
- **Dữ liệu:** Thời tiết (Weather) & Microblogs

---

## 📑 Mục lục

1. [Giới thiệu dự án](#-giới-thiệu-dự-án)
2. [Cấu trúc thư mục](#-cấu-trúc-thư-mục)
3. [Cài đặt môi trường](#-cài-đặt-môi-trường)
4. [Hướng dẫn chạy (Pipeline)](#-hướng-dẫn-chạy-pipeline)
5. [Kết quả đạt được](#-kết-quả-đạt-được)

---

## 📖 Giới thiệu dự án

Dự án phân tích dữ liệu lớn về **thời tiết** và **mạng xã hội** tại thành phố giả định **Vastopolis** nhằm truy vết nguồn gốc và sự lây lan của một dịch bệnh bí ẩn.

Nhóm **2.4** tập trung xử lý dữ liệu trong **giai đoạn cao điểm dịch (12/05 – 15/05)**.

**Mục tiêu kỹ thuật:**
- Xây dựng quy trình **ETL (Extract – Transform – Load)** tự động
- Đảm bảo **chất lượng dữ liệu (QA)** thông qua các luật kiểm tra logic
- Trực quan hóa dữ liệu theo **không gian (Geospatial)** và **thời gian (Time Series)**

---

## 📂 Cấu trúc thư mục

```text
2526-LTXLDL-Project-Nhom2.4/
├── raw/                      # Dữ liệu thô (Input)
│   ├── Microblogs.csv
│   ├── Weather.csv
│   ├── keywords.csv
│   └── Vastopolis_Map.png
├── processed/                # Dữ liệu đã xử lý (Output)
│   ├── microblogs_processed.csv
│   ├── stat_hourly_*.csv
│   └── keyword_location_*.csv
├── figures/                  # Biểu đồ & Bản đồ (Kết quả)
├── reports/                  # Báo cáo kỹ thuật & QA Summary
├── src/                      # Mã nguồn
│   ├── qa_analysis.ipynb             # [Bước 0] Kiểm tra dữ liệu
│   ├── microblogs_processed.ipynb   # [Bước 1] Tiền xử lý văn bản
│   ├── aggregation.ipynb             # [Bước 2] Tổng hợp dữ liệu
│   ├── visualization.ipynb           # [Bước 3] Trực quan hóa
│   └── setting_visualization.py      # Cấu hình chung
├── README.md
└── requirements.txt
