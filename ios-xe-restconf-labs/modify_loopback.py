from config import BASE_URL
import requests
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

url = f"{BASE_URL}/Cisco-IOS-XE-native:native/interface/Loopback=200"

payload = {
    "Cisco-IOS-XE-native:Loopback": {
        "name": 200,
        "description": "UPDATED via RESTCONF PATCH"
    }
}

response = requests.patch(
    url,
    json=payload,
    auth=("developer", "C1sco12345"),
    headers={
        "Accept": "application/yang-data+json",
        "Content-Type": "application/yang-data+json"
    },
    verify=False
)

print(response.status_code)
print(response.text)