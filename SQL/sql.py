import requests

url = "https://google.com"

cookies = {
    "sessionid": "abc123",
    "csrftoken": "xyz456"
}

response = requests.get(url, cookies=cookies)

print(response.status_code)
print(response.text)