# pip install requests pandas
import requests
import pandas as pd

url = "https://api.alternative.me/fng/"
params = {
    "limit": 30,
    "format": "json",
    "date_format": "kr"   # 한국식 날짜 (YYYY/MM/DD)
}

response = requests.get(url, params=params)
response.raise_for_status()
data = response.json()

df = pd.DataFrame(data["data"])
df["value"] = df["value"].astype(int)

# 이미 문자열 날짜이므로 unit='s' 제거
df["timestamp"] = pd.to_datetime(df["timestamp"], format="%Y/%m/%d")

print("📊 Fear & Greed Index (출처: https://api.alternative.me/fng/)\n")
print(df[["timestamp", "value", "value_classification"]])
