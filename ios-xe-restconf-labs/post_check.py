"""
post_check.py
---------------
Step 3 of change management: capture the state AFTER the change has been
applied. Uses the same run_id that pre_check.py created, so this snapshot
gets paired with the right "before" picture.
"""

from restconf_client import get
from target_config import INTERFACE_URL
from snapshot_utils import get_current_run_id, save_snapshot

run_id = get_current_run_id()

print(f"[{run_id}] POST-CHECK: capturing interface state after change...")
data = get(INTERFACE_URL)
path = save_snapshot(data, "post", run_id)

print(f"  saved -> {path}")
print("\nNext: run validate_change.py")