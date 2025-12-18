import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
import matplotlib.image as mpimg
import matplotlib.animation as animation
from matplotlib.backends.backend_pdf import PdfPages
from PIL import Image as PILImage
from IPython.display import display, Image
import os
import sys
import matplotlib as mpl
#-------------
#setting luu file pdf vector
mpl.use("pdf")   # backend vector

mpl.rcParams.update({
    "figure.figsize": (10, 6),
    "savefig.format": "pdf",
    "savefig.bbox": "tight",

    # Font vector (rất quan trọng)
    "pdf.fonttype": 42,   # TrueType
    "ps.fonttype": 42,

    # Chất lượng text
    "font.size": 12,
    "axes.labelsize": 13,
    "axes.titlesize": 14,
    "legend.fontsize": 11,
})
#-------------------

map_opts = {
    'top_lat': 42.3017, 'bottom_lat': 42.1609,
    'left_long': 93.1923, 'right_long': 93.5673
}

# Thư mục lưu ảnh
os.makedirs('../figures', exist_ok=True)

# Dữ liệu lọc
TARGET_DAYS = ['12_05', '13_05', '14_05', '15_05'] 


#--------------------
stats_dataframes = []

# Lấy thư mục chứa file .py hiện tại
base_dir = os.path.dirname(os.path.abspath(__file__))

# Trỏ đúng thư mục stat_hourly (dựa trên vị trí file .py)
stat_dir = os.path.join(base_dir, '..', 'processed', 'stat_hourly')


# Đọc file
all_stats_files = os.listdir(stat_dir)
stats_dataframes = []

for filename in all_stats_files:
    if filename.endswith('.csv') and any(day in filename for day in TARGET_DAYS):
        parts = filename.replace('.csv', '').split('_')
        hour, day, month = parts[2], parts[3], parts[4]

        file_path = os.path.join(stat_dir, filename)
        df_temp = pd.read_csv(file_path)
        df_temp['average_wind_speed'] = df_temp['average_wind_speed'].fillna(0)
        df_temp['time'] = pd.to_datetime(f"2011-{month}-{day} {hour}:00:00")
        stats_dataframes.append(df_temp)

#dataframe tu cac csv time_keyword_weather trong ngay 12/5-15/5
df_stats = pd.concat(stats_dataframes, ignore_index=True)

#--------------------


map_dataframes = []
stat_dir2 = os.path.join(base_dir, '..', 'processed', 'keyword_location_mapping_hourly')
all_map_files = os.listdir(stat_dir2)

for filename in all_map_files:
    if filename.endswith('.csv') and any(day in filename for day in TARGET_DAYS):
        parts = filename.replace('.csv', '').split('_')
        hour, day, month = parts[-3], parts[-2], parts[-1]
        
        file_path = os.path.join(stat_dir2, filename)
        df_temp = pd.read_csv(file_path)
        df_temp['time'] = pd.to_datetime(f"2011-{month}-{day} {hour}:00:00")
        map_dataframes.append(df_temp)

#datafrae tu cac csv mapping time_keyword_location
df_loc = pd.concat(map_dataframes, ignore_index=True)
#--------------------


#Lọc từ khóa là triệu chứng bệnh
base_dir = os.path.dirname(os.path.abspath(__file__))

# Ghép đường dẫn tới processed/keywords.csv
csv_path = os.path.join(base_dir, '..', 'processed', 'keywords.csv')
check_system = pd.read_csv(csv_path)
symptoms_list = check_system.loc[check_system['category'] == 'symptom_keyword']['keyword'].to_list()
health_context_list = check_system.loc[check_system['category'] == 'health_context']['keyword'].to_list()
symptom_severity_list = check_system.loc[check_system['category'] == 'symptom_severity']['keyword'].to_list()

def is_symptom(val):
    return val in symptoms_list

def is_severity(val):
    return val in symptom_severity_list

def is_health(val):
    return val in health_context_list

#Dataframe với từ khóa là triệu chứng bệnh
df_stats_viz = df_stats[(df_stats['keyword'].apply(is_symptom)) | (df_stats['keyword'].apply(is_severity)) | (df_stats['keyword'].apply(is_health))]
df_loc_viz = df_loc[(df_loc['keyword'].apply(is_symptom)) | (df_loc['keyword'].apply(is_severity)) | (df_loc['keyword'].apply(is_health))]



