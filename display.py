from utils import hitung_aqi, kategori_aqi, generate_bar
from datetime import datetime

def print_output(df):
    now = datetime.now().replace(minute=0, second=0, microsecond=0)
    now_str = now.strftime("%Y-%m-%d %H:%M")

    row = df[df["date"] == now_str]

    if row.empty:
        row = df.iloc[-1]
    else:
        row = row.iloc[0]

    bar = generate_bar(row["AQI_Final"], length=25)

    print("\n DATA KUALITAS UDARA")
    print(f"""
Waktu Data : {row['date']}  (dari API)
Waktu Sekarang : {datetime.now().strftime("%Y-%m-%d %H:%M")}
AQI        : {row['AQI_Final']:.0f}  {bar}
Kategori   : {row['Kategori']}
Saran      : {row['Saran']}
PM2.5      : {row['pm2_5']}
PM10       : {row['pm10']}
-------------------------------------------
""")



