"""
target_config.py
------------------
Defines WHAT this change management run is changing.

Same relationship to the change-management scripts as config.py has to
restconf_client.py: config.py holds connection info (how to reach the
router), this file holds change info (what we intend to change and to
what value). Keeping them separate means editing the target of a change
never risks touching your credentials, and vice versa.

To manage a different interface or push a different config next time,
this is the only file you should need to edit.
"""

from config import BASE_URL

INTERFACE_URL = f"{BASE_URL}/Cisco-IOS-XE-native:native/interface"

LOOPBACK_ID = 200
LOOPBACK_URL = f"{BASE_URL}/Cisco-IOS-XE-native:native/interface/Loopback={LOOPBACK_ID}"

INTENDED_CONFIG = {
    "Cisco-IOS-XE-native:Loopback": {
        "name": LOOPBACK_ID,
        "description": "Created via RESTCONF - change managed",
        "ip": {
            "address": {
                "primary": {
                    "address": "10.200.200.1",
                    "mask": "255.255.255.0"
                }
            }
        }
    }
}