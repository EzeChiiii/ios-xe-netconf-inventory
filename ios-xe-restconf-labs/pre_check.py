"""
pre_check.py
-------------
Step 1 of change management: capture the current state BEFORE any change
is applied. This starts a new "run" — post_check.py and validate_change.py
will automatically pick up this same run via snapshot_utils.
"""

from restconf_client import get
from target_config import INTERFACE_URL
from snapshot_utils import new_run_id, save_snapshot

run_id = new_run_id()

print(f"[{run_id}] PRE-CHECK: capturing current interface state...")
data = get(INTERFACE_URL)
path = save_snapshot(data, "pre", run_id)

print(f"  saved -> {path}")
print(f"\nRun ID: {run_id}")
print("Next: run apply_change.py, then post_check.py, then validate_change.py")