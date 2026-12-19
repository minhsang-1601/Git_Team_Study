import json
import urllib.request
from datetime import datetime // dev-B sua

def fetch_and_save_weather():
    # API miễn phí lấy dữ liệu thời tiết hiện tại ở khu vực Tokyo/Saitama
    url = "https://open-meteo.com"
    
    try:
        with urllib.request.urlopen(url, timeout=10) as response:
            data = json.loads(response.read().decode("utf-8"))
            
        weather_info = {
            "fetched_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "location": "Tokyo / Saitama Area",
            "temperature_c": data["current_weather"]["temperature"],
            "windspeed_kmh": data["current_weather"]["windspeed"]
        }
        
        filename = "weather_log.json"
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(weather_info, f, ensure_ascii=False, indent=4)
            
        print(f"Đã lưu thành công vào {filename}: {weather_info}")
        
    except Exception as e:
        print(f"Lỗi khi lấy dữ liệu: {e}")

if __name__ == "__main__":
    fetch_and_save_weather()
