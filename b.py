import requests

response = requests.get("https://api.ipify.org/")
response.raise_for_status()
print(response.text)
