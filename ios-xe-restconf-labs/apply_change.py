"""
apply_change.py
-----------------
Step 2 of change management: push the intended change.

Same pattern as create_loopback.py, but goes through the shared
restconf_client instead of hardcoding requests/auth/headers, and pulls
the payload from target_config.py instead of hardcoding it inline.
"""

import sys

from restconf_client import put
from target_config import LOOPBACK_URL, INTENDED_CONFIG

print(f"APPLYING CHANGE: PUT {LOOPBACK_URL}")
response = put(LOOPBACK_URL, INTENDED_CONFIG)

print(f"  HTTP {response.status_code}")

if response.status_code not in (200, 201, 204):
    print(f"  FAILED: {response.text}")
    print("\nChange was NOT confirmed successful. Do not proceed to post_check.py")
    print("until you've investigated — treat the device state as unknown.")
    sys.exit(1)

print("\nChange request accepted by the device.")
print("Next: run post_check.py")