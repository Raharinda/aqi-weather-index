from geocode import get_city_coordinates
from api import fetch_air_quality, build_dataframe
from utils import compute_aqi
from display import print_output


def main():
    while True:
        # User input kota
        latitude, longitude = get_city_coordinates()

        # Ambil data dari API
        response = fetch_air_quality(latitude, longitude)
        print(f"Elevation: {response.Elevation()} m asl")
        print(f"Timezone difference to GMT+0: {response.UtcOffsetSeconds()}s\n")

        # Olah data
        df = build_dataframe(response)
        df = compute_aqi(df)

        # Tampilkan hasil AQI
        print_output(df)

        # Tanya user apakah mau cek lagi
        ulang = input("Cek kota lain? (y/n): ").lower().strip()

        if ulang != "y":
            print("Ywdh")
            break


if __name__ == "__main__":
    main()
