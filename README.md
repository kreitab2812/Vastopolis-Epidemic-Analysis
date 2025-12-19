# Project #2 — Vastopolis Epidemic

![Python](https://img.shields.io/badge/Python-3.13.7-blue)
![Course](https://img.shields.io/badge/Course-Data_Processing-green)
![School](https://img.shields.io/badge/School-UET_VNU-red)

**Môn học:** Lập trình xử lý dữ liệu (INT3404)  
**Học kỳ:** 1, 2025–2026  
**Trường:** Đại học Công nghệ, ĐHQG Hà Nội (UET-VNU)

---

## 📋 Thông tin Nhóm 2.4

| Thành viên | MSSV | Vai trò chính |
| :--- | :--- | :--- |
| Đinh Mạnh Cường | 24022274 | Setup code, git, qa |
| Trịnh Minh Đức | 24022298 | Xử lý và làm sạch data, figures, reports |
| Dương Đức Minh | 24022400 | Tổng hợp data, figures, reports |

**Phạm vi dữ liệu phân công:**
* Thời gian: 12/05/2011 – 15/05/2011 (4 ngày)
* Dữ liệu: Thời tiết (weather, wind direction, wind speed), Microblogs (text và tọa độ), Population (dân số các vùng), Map Vastopolis

---

## 📚 Mục lục
1. [Giới thiệu dự án](#1-giới-thiệu-dự-án)
2. [Cấu trúc thư mục](#2-cấu-trúc-thư-mục)
3. [Cài đặt môi trường](#3-cài-đặt-môi-trường)
4. [Hướng dẫn chạy code](#4-hướng-dẫn-chạy-code)
5. [Mô tả các file chính](#5-mô-tả-các-file-chính)
6. [Kết quả đầu ra](#6-kết-quả-đầu-ra)
7. [Khắc phục sự cố](#7-khắc-phục-sự-cố)

---

## 1. Giới thiệu dự án

Dự án phân tích dữ liệu lớn về thời tiết và mạng xã hội tại thành phố giả định **Vastopolis** nhằm truy vết nguồn gốc và sự lây lan của một dịch bệnh bí ẩn.

Nhóm 2.4 tập trung xử lý và phân tích dữ liệu trong giai đoạn cao điểm dịch (từ 12/05 đến 15/05/2011).

**Mục tiêu kỹ thuật:**
* ✅ Xây dựng quy trình ETL (Extract – Transform – Load) tự động
* ✅ Đảm bảo chất lượng dữ liệu (QA) thông qua các luật kiểm tra logic
* ✅ Trực quan hóa dữ liệu theo không gian (Geospatial) và thời gian (Time Series)
* ✅ Phân tích nâng cao với KPI, tương quan thời tiết-triệu chứng, phát hiện điểm nguồn

---

## 2. Cấu trúc thư mục

```text
2526-LTXLDL-Project--AIT2006-3-2.4-/
├── raw/                          # 📥 Dữ liệu thô (Input - KHÔNG SỬA)
│   ├── Microblogs.csv           # 50+ MB text posts với tọa độ
│   ├── Weather.csv              # Dữ liệu thời tiết từng giờ
│   ├── keywords.csv             # Danh sách từ khóa triệu chứng
│   └── Population.csv           # Dân số các khu vực
│
├── processed/                    # 📊 Dữ liệu đã xử lý (Output)
│   ├── microblogs_processed.csv # Microblogs đã làm sạch
│   ├── weather_processed.csv    # Thời tiết đã xử lý
│   ├── keywords_processed.csv   # Keywords đã phân loại
│   ├── population_processed.csv # Population đã chuẩn hóa
│   ├── keywords.csv             # Keywords
│   ├── stat_hourly/             # Thống kê từ khóa theo giờ
│   ├── keyword_location_mapping_hourly/ # Mapping keyword-location
│   └── KPI/                     # Các chỉ số KPI tính toán
│
├── figures/                      # 📈 Biểu đồ & Visualization
│   ├── bar_disease_state.pdf    # Biểu đồ cột thống kê bệnh theo state
│   ├── bar_top_symptoms.pdf     # Top triệu chứng phổ biến
│   ├── daily_trend_by_zone.pdf  # Xu hướng theo ngày từng zone
│   ├── mapping_symptoms_full.pdf # Bản đồ triệu chứng đầy đủ
│   ├── top_disease_kw_byzone.pdf # Keywords bệnh theo zone
│   ├── pain_symptoms_pie_chaart.pdf # Triệu chứng đau cụ thể
│   ├── top_symptom_kw_hours_day.pdf # Triệu chứng theo giờ trong ngày
│   ├── total_disease_trend_4days.pdf # Xu hướng tổng 4 ngày
│   ├── vastopolis_infection_heatmap.pdf # Heatmap lây nhiễm
│   ├── Vastopolis_outbreak_timelapse.gif # GIF timelapse dịch bùng phát
│   ├── Wind_Dir.svg              # Biểu đồ hướng gió (SVG)
│   ├── qa/                       # QA analysis charts
│   ├── Vastopolis_Maps/         # Bản đồ lan truyền dịch chi tiết
│   ├── wind_direction/          # Phân tích hướng gió chi tiết
│   └── Wordcloud_Symptoms/      # Word clouds triệu chứng
│
├── reports/                      # 📄 Báo cáo
│   ├── qa_summary.csv           # Tổng hợp QA issues
│   └──report-2526-LTXLDL-Project--AIT2006-3-2.4.pdf           # Báo cáo
├── src/                          # 💻 Source Code
│   ├── setting_visualization.py # 🔧 Module config chung (QUAN TRỌNG)
│   │
│   ├── data_processed.ipynb     # [1] Xử lý tất cả dữ liệu thô
│   ├── qa_analysis.ipynb        # [2] Kiểm tra chất lượng dữ liệu
│   ├── microblogs_processed.ipynb # [3] Tiền xử lý text microblogs
│   ├── aggregation.ipynb        # [4] Tổng hợp data theo giờ
│   │
│   ├── kpi.ipynb                # [5] Tính toán KPI (ΔVz, C', F_peak...)
│   ├── graphs_for_analyse.ipynb # [6] Vẽ graphs phân tích
│   ├── visualization_graphs.ipynb # [7] Visualization chính
│   ├── wind_affect_disease.ipynb # [8] Phân tích tác động gió
│   ├── advances_analyse.ipynb   # [9] Phân tích nâng cao
│   └── new.ipynb                # [10] Phân tích triệu chứng đau cụ thể
│
├── README.md                     
└── requirements.txt              # 📦 Dependencies Python
```

---

## 3. Cài đặt môi trường

### ✅ Yêu cầu hệ thống
- **Python:** 3.13.7 (hoặc 3.10+)
- **OS:** Windows/Linux/macOS
- **RAM:** Tối thiểu 4GB (khuyến nghị 8GB do file microblogs > 50MB)
- **Disk:** ~500MB cho data + dependencies

### 📦 Bước 1: Clone repository
```bash
git clone https://github.com/MinhDuclearnAI/2526-LTXLDL-Project--AIT2006-3-2.4-.git
cd 2526-LTXLDL-Project--AIT2006-3-2.4-
```

### 📦 Bước 2: Tạo môi trường ảo (khuyến nghị)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/macOS
python3 -m venv venv
source venv/bin/activate
```

### 📦 Bước 3: Cài đặt dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

**Kiểm tra cài đặt:**
```bash
python -c "import pandas, numpy, matplotlib, seaborn, plotly, wordcloud; print('✅ All packages installed!')"
```

### 🔧 Bước 4: Cài đặt Jupyter kernel (nếu dùng VS Code)
```bash
python -m ipykernel install --user --name=btlxldl --display-name "Python (BTLXLDL)"
```

---

## 4. Hướng dẫn chạy code

### 🎯 Quy trình đầy đủ (Chạy lần đầu)

Thực hiện các notebook trong thư mục `src/` theo đúng thứ tự sau:

#### **Bước 1️⃣: Xử lý dữ liệu thô → processed**
```
📁 File: src/data_processed.ipynb
🎯 Mục đích: Chuyển đổi tất cả dữ liệu từ raw/ sang processed/
⏱️ Thời gian: ~3-5 phút
📤 Output: 
   - processed/microblogs_processed.csv
   - processed/weather_processed.csv
   - processed/keywords_processed.csv
   - processed/population_processed.csv
```

**Cách chạy:**
- Mở `src/data_processed.ipynb` trong VS Code/Jupyter
- Chọn kernel `Python (BTLXLDL)`
- Chạy tất cả cells: `Run All`

---

#### **Bước 2️⃣: Kiểm tra chất lượng dữ liệu (QA)**
```
📁 File: src/qa_analysis.ipynb
🎯 Mục đích: Phát hiện lỗi format, null values, logic errors
⏱️ Thời gian: ~2-3 phút
📤 Output:
   - reports/qa_summary.csv
   - figures/qa/*.png
```

**Cách chạy:**
- Mở `src/qa_analysis.ipynb`
- Run All cells
- Xem kết quả QA trong `reports/qa_summary.csv`

---

#### **Bước 3️⃣: Tiền xử lý văn bản microblogs**
```
📁 File: src/microblogs_processed.ipynb
🎯 Mục đích: Làm sạch text, tách keywords, phân loại triệu chứng
⏱️ Thời gian: ~2-4 phút (file 50+ MB)
📤 Output: Cập nhật processed/microblogs_processed.csv với keywords
```

**Lưu ý:** Nếu đã chạy `data_processed.ipynb`, file này có thể bỏ qua hoặc chạy lại để cập nhật.

---

#### **Bước 4️⃣: Tổng hợp dữ liệu theo giờ**
```
📁 File: src/aggregation.ipynb
🎯 Mục đích: Tạo stat_hourly và keyword_location_mapping
⏱️ Thời gian: ~5-10 phút
📤 Output:
   - processed/stat_hourly/*.csv (96 files: 24h × 4 days)
   - processed/keyword_location_mapping_hourly/*.csv
```

**Cách chạy:**
- Mở `src/aggregation.ipynb`
- Run All cells
- Đợi tạo 96 files hourly statistics

---

#### **Bước 5️⃣: Tính toán KPI**
```
📁 File: src/kpi.ipynb
🎯 Mục đích: Tính các chỉ số KPI (ΔVz, C_prime, F_peak, P_nocturnal...)
⏱️ Thời gian: ~1-2 phút
📤 Output: processed/KPI/*.csv
```

**Các KPI chính:**
- **ΔVz** (Biến động Biên thiên Rủi ro): Đo tốc độ gia tăng ca bệnh
- **C_prime** (Mật độ hội tụ): Phát hiện điểm nguồn dịch
- **F_peak** (Cường độ đỉnh): Xác định thời điểm cao trào
- **P_nocturnal** (Tỷ lệ ban đêm): Phân tích mẫu thời gian

---

#### **Bước 6️⃣-9️⃣: Visualization & Analysis**
```
📁 File: src/graphs_for_analyse.ipynb         [Graphs chính]
📁 File: src/visualization_graphs.ipynb       [Bản đồ + wordclouds]
📁 File: src/wind_affect_disease.ipynb        [Phân tích gió]
📁 File: src/advances_analyse.ipynb           [Phân tích nâng cao]
⏱️ Thời gian: ~3-5 phút mỗi file
📤 Output: figures/*.pdf, figures/*.png
```

**Cách chạy:** Mở từng file → Run All

---

#### **Bước 🔟: Phân tích triệu chứng đau cụ thể**
```
📁 File: src/new.ipynb
🎯 Mục đích: Tìm triệu chứng đau theo body parts (headache, stomach pain...)
⏱️ Thời gian: ~1-2 giây (đã tối ưu!)
📤 Output: DataFrame df_specific_symptoms
```

**Lưu ý đặc biệt:** File này phải chạy **SAU** các bước 1-4 vì sử dụng:
- `setting_visualization.py` (load df_stats, df_loc)
- Dữ liệu từ `processed/stat_hourly/` và `processed/keyword_location_mapping_hourly/`

---

### ⚡ Quy trình nhanh (Đã có data processed)

Nếu đã chạy Bước 1-4 và có đầy đủ folder `processed/`, có thể chạy trực tiếp:

```
src/kpi.ipynb                    → Tính KPI
src/graphs_for_analyse.ipynb     → Vẽ graphs
src/visualization_graphs.ipynb   → Tạo figures
src/new.ipynb                    → Phân tích triệu chứng đau
```

---

## 5. Mô tả các file chính

### 🔧 `setting_visualization.py` (Module quan trọng)
**Mục đích:** Module config chung được import bởi nhiều notebooks

**Chức năng:**
- Load `df_stats` từ `processed/stat_hourly/` (thống kê keyword theo giờ)
- Load `df_loc` từ `processed/keyword_location_mapping_hourly/` (tọa độ keywords)
- Định nghĩa `map_opts` (bounding box bản đồ Vastopolis)
- Cấu hình matplotlib để xuất PDF vector quality

**Cách sử dụng:**
```python
from setting_visualization import *
# Tự động có: df_stats, df_loc, df_stats_viz, df_loc_viz, map_opts
```

---

### 📊 `kpi.ipynb` - Tính KPI
**KPI chính:**
1. **IR (Infection Rate)** = (cases / population) × 10,000
2. **ΔVz (Volatility Risk)** = (IR_end - IR_min) / IR_min × 100%
3. **C_prime (Convergence Density)** = Phát hiện hotspots
4. **F_peak (Peak Force)** = Max infection rate trong ngày
5. **P_nocturnal (Nocturnal Proportion)** = % ca bệnh ban đêm

---

### 📈 `visualization_graphs.ipynb` - Visualization
**Output:**
- Bản đồ Vastopolis với phân bố ca bệnh
- Word clouds triệu chứng bệnh
- Time series biểu đồ
- Heatmaps theo khu vực

---

### 🌬️ `wind_affect_disease.ipynb` - Phân tích gió
**Mục đích:** Tìm tương quan giữa hướng gió, tốc độ gió và sự lan truyền dịch

**Output:**
- Wind rose diagrams
- Correlation heatmaps
- Scatter plots gió vs ca bệnh

---

### 💊 `new.ipynb` - Phân tích triệu chứng đau
**Mục đích:** Tìm các triệu chứng đau cụ thể (headache, stomach pain, chest pain...)

**Pain keywords:** `ache`, `pain`, `hurt`, `sore`

**Body parts:** `lung`, `throat`, `stomach`, `head`, `chest`, `back`, `muscle`, `joint`, `abdomen`, `tooth`, `neck`, `shoulder`, `knee`, `hip`, `leg`, `arm`...

**Output:** DataFrame với columns:
- `symptom`: e.g., "headache", "stomach pain"
- `count`: Số lượng mentions
- `body_part`: Bộ phận cơ thể
- `pain_type`: Loại đau
- `category`: Phân loại
- `organ_group`: Nhóm cơ quan (Hô hấp, Tiêu hóa, Thần kinh, Cơ xương khớp)

**⚡ Tối ưu hóa:** Chạy chỉ 1-2 giây nhờ sử dụng df_stats thay vì đọc 50MB CSV!

---

## 6. Kết quả đầu ra

### 📊 Processed Data
| File | Mô tả | Size |
|------|-------|------|
| `microblogs_processed.csv` | Microblogs đã làm sạch với keywords | ~50-70 MB |
| `weather_processed.csv` | Dữ liệu thời tiết chuẩn hóa | ~1 MB |
| `keywords_processed.csv` | Keywords phân loại | ~100 KB |
| `stat_hourly/*.csv` | 96 files thống kê theo giờ | ~10-20 MB |
| `keyword_location_mapping_hourly/*.csv` | Mapping keywords-location | ~5-10 MB |

### 📈 Figures & Reports
| Thư mục | Nội dung |
|---------|----------|
| `figures/qa/` | QA analysis charts (null values, outliers...) |
| `figures/Vastopolis_Maps/` | Bản đồ lan truyền dịch theo thời gian |
| `figures/wind_direction/` | Wind rose, correlation với dịch bệnh |
| `figures/Wordcloud_Symptoms/` | Word clouds triệu chứng nổi bật |
| `reports/qa_summary.csv` | Tổng hợp chi tiết lỗi dữ liệu |

---

## 7. Khắc phục sự cố

### ❌ Lỗi: `ModuleNotFoundError: No module named 'pandas'`
**Giải pháp:**
```bash
pip install -r requirements.txt
```

### ❌ Lỗi: `FileNotFoundError: raw/Microblogs.csv`
**Nguyên nhân:** Thiếu dữ liệu thô

**Giải pháp:** Đảm bảo folder `raw/` chứa đầy đủ:
- `Microblogs.csv`
- `Weather.csv`
- `keywords.csv`
- `Population.csv`

### ❌ Lỗi: `UnicodeDecodeError`
**Nguyên nhân:** Encoding không đúng

**Giải pháp:** Code đã set sẵn `encoding='latin-1'`. Không thay đổi!

### ❌ Lỗi: `NameError: name 'df_stats' is not defined`
**Nguyên nhân:** Chưa import `setting_visualization.py`

**Giải pháp:** Chạy cell đầu tiên:
```python
from setting_visualization import *
```

### ❌ Lỗi: Notebook chạy quá chậm
**Nguyên nhân:** File microblogs 50+ MB

**Giải pháp:**
1. Đảm bảo đã chạy `data_processed.ipynb` → tạo processed data
2. Sử dụng `df_stats` và `df_loc` thay vì đọc lại CSV (như trong `new.ipynb`)
3. Restart kernel và clear outputs: `Kernel` → `Restart & Clear Output`

### ❌ Lỗi: Thiếu folder `processed/stat_hourly/`
**Nguyên nhân:** Chưa chạy `aggregation.ipynb`

**Giải pháp:** Chạy đầy đủ quy trình từ Bước 1-4 trong mục [Hướng dẫn chạy code](#4-hướng-dẫn-chạy-code)

---

## 📞 Liên hệ & Hỗ trợ

Nếu gặp vấn đề, liên hệ nhóm 2.4:
- **Đinh Mạnh Cường** (24022274) - Setup & QA
- **Trịnh Minh Đức** (24022298) - Data processing
- **Dương Đức Minh** (24022400) - Visualization & Reports

---

## 📜 License

Project for educational purposes - UET VNU, INT3404 Course

---

**🎉 Chúc bạn phân tích dữ liệu thành công!**