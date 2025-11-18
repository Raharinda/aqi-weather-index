from geopy.geocoders import Nominatim
from geopy.exc import GeocoderUnavailable, GeocoderTimedOut

def get_city_coordinates():
    geolocator = Nominatim(user_agent="geoapi")

    while True:
        city = input("Masukkan nama kota: ")

        try:
            location = geolocator.geocode(city, timeout=10)
            if location:
                print(f"\nKota ditemukan: {location.address}")
                print(f"Koordinat: {location.latitude}, {location.longitude}\n")
                return location.latitude, location.longitude
            else:
                print("Kota tidak ditemukan, contoh (Yogyakarta).\n")

        except (GeocoderUnavailable, GeocoderTimedOut):
            print("Server Timeout. Coba lagi.\n")
