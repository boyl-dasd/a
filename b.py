import requests

response = requests.get("https://api.ipify.org/")
response.raise_for_status()  # 如果 HTTP 状态码不是 2xx，抛出异常
print(response.text)

response = requests.get("https://api.ipify.org/")
response.raise_for_status()  # 如果 HTTP 状态码不是 2xx，抛出异常
print(response.text)

url = "https://fapi.binance.com/fapi/v1/klines"
params = {
    "interval": "1h",
    "limit": 1,
    "symbol": "BTCUSDT",
}
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36"
}

try:
    response = requests.get(url, params=params, headers=headers, timeout=10)
    response.raise_for_status()
    data = response.json()
    print(data)
except requests.exceptions.RequestException as e:
    print(f"请求失败: {e}")
