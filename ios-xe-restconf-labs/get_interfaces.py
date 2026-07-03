from config import BASE_URL
from restconf_client import get

url = f"{BASE_URL}/Cisco-IOS-XE-native:native/interface"

data = get(url)

print(data)