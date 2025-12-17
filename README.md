# Project #2 — Vastopolis Epidemic

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Course](https://img.shields.io/badge/Course-Data_Processing-green)
![School](https://img.shields.io/badge/School-UET_VNU-red)

**Môn học:** Lập trình xử lý dữ liệu (INT3404)
**Học kỳ:** 1, 2025–2026
**Trường:** Đại học Công nghệ, ĐHQG Hà Nội (UET-VNU)

---

## Thông tin Nhóm 2.4

| Thành viên | MSSV | Vai trò chính |
| :--- | :--- | :--- |
| Đinh Mạnh Cường | 24022274 | [Setup code, git, qa, reports] |
| Trịnh Minh Đức | 24022298 | [Xử lý và làm sạch data, figures, reports] |
| Dương Đức Minh | 24022400 | [Tổng hợp data, figures, reports] |

**Phạm vi dữ liệu phân công:**
* Thời gian: 12/05/2011 – 15/05/2011 (4 ngày)
* Dữ liệu: Thời tiết (weather, wind direction, wind speed), Microblogs (text và tọa độ),
population(dữ liệu dân số các vùng), map Vastopolis.

---

## Mục lục
1. [Giới thiệu dự án](#1-giới-thiệu-dự-án)
2. [Cấu trúc thư mục](#2-cấu-trúc-thư-mục)
3. [Cài đặt môi trường](#3-cài-đặt-môi-trường)
4. [Quy trình thực hiện (Pipeline)](#4-quy-trình-thực-hiện-pipeline)
5. [Kết quả đạt được](#5-kết-quả-đạt-được)
---

## 1. Giới thiệu dự án

Dự án phân tích dữ liệu lớn về thời tiết và mạng xã hội tại thành phố giả định Vastopolis nhằm truy vết nguồn gốc và sự lây lan của một dịch bệnh bí ẩn.

Nhóm 2.4 tập trung xử lý dữ liệu trong giai đoạn cao điểm dịch (từ 12/05 đến 15/05).

**Mục tiêu kỹ thuật:**
* Xây dựng quy trình ETL (Extract – Transform – Load) tự động.
* Đảm bảo chất lượng dữ liệu (QA) thông qua các luật kiểm tra logic.
* Trực quan hóa dữ liệu theo không gian (Geospatial) và thời gian (Time Series).
* Phân tích nâng cao, đưa ra dự đoán và kết luận.

---

## 2. Cấu trúc thư mục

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
│   ├── qa_analysis.ipynb             # Bước 1: Kiểm tra dữ liệu
│   ├── microblogs_processed.ipynb    # Bước 2: Tiền xử lý văn bản
│   ├── aggregation.ipynb             # Bước 3: Tổng hợp dữ liệu
│   ├── visualization.ipynb           # Bước 4: Trực quan hóa
│   └── setting_visualization.py      # Cấu hình chung
├── README.md
└── requirements.txt
```

---

## 3. Cài đặt môi trường

**Yêu cầu:** Python 3.10 trở lên.

**Bước 1:** Mở terminal tại thư mục gốc của dự án.

**Bước 2:** Chạy lệnh sau để cài đặt các thư viện cần thiết:
```bash
pip install -r requirements.txt
```

**Lưu ý quan trọng về Encoding:**
* Dữ liệu gốc chứa các ký tự đặc biệt (Latin-1 / ISO-8859-1).
* Mã nguồn đã được cấu hình sẵn để xử lý encoding, vui lòng không thay đổi tham số encoding trong các hàm `read_csv`.

---

## 4. Quy trình thực hiện (Pipeline)

Vui lòng chạy các file trong thư mục `src/` theo đúng thứ tự sau để đảm bảo luồng dữ liệu chính xác:

### Bước 1: Kiểm tra chất lượng dữ liệu (QA)
* **File:** `src/qa_analysis.ipynb`
* **Mô tả:** Quét dữ liệu thô để phát hiện lỗi format, giá trị null và lỗi logic (ví dụ: tốc độ gió âm, tọa độ sai, timestamp không hợp lệ).
* **Input:** `raw/Microblogs.csv`, `raw/Weather.csv`
* **Output:** `reports/qa_summary.csv`, `figures/qa_*.png`

### Bước 2: Tiền xử lý văn bản
* **File:** `src/microblogs_processed.ipynb`
* **Mô tả:** Làm sạch văn bản microblogs, chuẩn hóa chữ thường và phân loại từ khóa (Triệu chứng bệnh so với Từ khóa thường).
* **Output:** `processed/microblogs_processed.csv`

### Bước 3: Tổng hợp dữ liệu
* **File:** `src/aggregation.ipynb`
* **Mô tả:** Upsample dữ liệu thời tiết (từ 1 giờ thành từng phút), gộp dữ liệu thời tiết vào từng bài blog và tạo thống kê tần suất từ khóa theo giờ.
* **Output:** `processed/stat_hourly_HH_DD_MM.csv`, `processed/keyword_location_mapping_hourly_*.csv`

### Bước 4: Trực quan hóa và phân tích
* **File:** `src/visualization.ipynb`
* **Mô tả:** Vẽ bản đồ lan truyền dịch và phân tích xu hướng theo thời gian.
* **Output:** Các file hình ảnh (.png, .pdf) trong thư mục `figures/`

---

## 5. Kết quả đạt được

| Loại kết quả | Tên file | Mô tả |
| :--- | :--- | :--- |
| Báo cáo QA | `qa_summary.csv` | Thống kê chi tiết lỗi dữ liệu |
| Bản đồ dịch bệnh | `Vastopolis_Maps_*.pdf` | Phân bố ca nghi nhiễm theo thời gian |
| Đám mây triệu chứng | `Wordcloud_Symptoms_*.pdf` | Các từ khóa triệu chứng nổi bật |
| Biểu đồ xu hướng | (Nhiều file) | Phân tích sự bùng phát theo khung giờ |