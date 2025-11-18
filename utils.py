import pandas as pd

pm25_bp = [
    (0.0, 12.0, 0, 50),
    (12.1, 35.4, 51, 100),
    (35.5, 55.4, 101, 150),
    (55.5, 150.4, 151, 200),
    (150.5, 250.4, 201, 300),
    (250.5, 500.4, 301, 500)
]

pm10_bp = [
    (0, 54, 0, 50),
    (55, 154, 51, 100),
    (155, 254, 101, 150),
    (255, 354, 151, 200),
    (355, 424, 201, 300),
    (425, 604, 301, 500)
]

def hitung_aqi(nilai, batas):
    for Clow, Chigh, Ilow, Ihigh in batas:
        if Clow <= nilai <= Chigh:
            return ((Ihigh - Ilow) / (Chigh - Clow)) * (nilai - Clow) + Ilow
    return None

def kategori_aqi(aqi):
    if pd.isna(aqi):
        return "Data Tidak Tersedia"
    if aqi <= 50:
        return "Baik"
    elif aqi <= 100:
        return "Sedang"
    elif aqi <= 150:
        return "Tidak sehat (sensitif)"
    elif aqi <= 200:
        return "Tidak sehat"
    elif aqi <= 300:
        return "Sangat tidak sehat"
    else:
        return "Berbahaya"
    
def generate_bar(aqi, length=20):
    if pd.isna(aqi):
        return ""
    filled = int((aqi / 500) * length)
    empty = length - filled
    return "█" * filled + "░" * empty

def saran_aqi(kategori):
    if kategori == "Baik":
        return "Gasss! Aktivitas outdoor aman"
    elif kategori == "Sedang":
        return "Masih aman, yang sensitif boleh pakai masker."
    elif kategori == "Tidak sehat (sensitif)":
        return "Kelompok sensitif sebaiknya kurangi aktivitas luar."
    elif kategori == "Tidak sehat":
        return "Disarankan di dalam ruangan. pakai masker kalau keluar."
    elif kategori == "Sangat tidak sehat":
        return "Udara buruk banget, hindari kegiatan di luar."
    else:
        return "Berbahaya! Semua orang sebaiknya tidak beraktivitas outdoor."



def compute_aqi(df):
    df["AQI_PM2_5"] = df["pm2_5"].apply(lambda x: hitung_aqi(x, pm25_bp))
    df["AQI_PM10"]  = df["pm10"].apply(lambda x: hitung_aqi(x, pm10_bp))
    df["AQI_Final"] = df[["AQI_PM2_5", "AQI_PM10"]].max(axis=1)
    df["Kategori"] = df["AQI_Final"].apply(kategori_aqi)
    df["Saran"] = df["Kategori"].apply(saran_aqi)
    return df

