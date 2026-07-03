from ncclient import manager
from config import *

def connect():
    return manager.connect(
        host=HOST,
        port=PORT,
        username=USERNAME,
        password=PASSWORD,
        hostkey_verify=False,
        device_params={"name": "iosxe"},
        timeout=TIMEOUT,
    )