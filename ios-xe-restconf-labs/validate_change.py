"""
validate_change.py
--------------------
Step 4 of change management: compare the pre and post snapshots for the
current run and answer two questions:

  1. Did the target interface land with the exact values we intended?
  2. Did anything else on the box change that we did NOT intend?

Exits with:
  0 - success, target correct, nothing else changed
  1 - target did not land as intended
  2 - target is correct, but unintended changes were also detected
"""

import json
import sys

from snapshot_utils import get_current_run_id, load_snapshot, diff_trees, flatten_interfaces, OUTPUT_DIR
from target_config import LOOPBACK_ID, INTENDED_CONFIG


def validate_target(after_flat):
    """Confirm the loopback we changed actually landed the way we intended."""
    key = f"Loopback{LOOPBACK_ID}"
    actual = after_flat.get(key)
    expected = INTENDED_CONFIG["Cisco-IOS-XE-native:Loopback"]

    if actual is None:
        return False, f"{key} not found in post-check snapshot at all."

    mismatches = []
    for field in ("description",):
        if actual.get(field) != expected.get(field):
            mismatches.append(f"{field}: expected {expected.get(field)!r}, got {actual.get(field)!r}")

    actual_ip = actual.get("ip", {}).get("address", {}).get("primary", {})
    expected_ip = expected["ip"]["address"]["primary"]
    for field in ("address", "mask"):
        if actual_ip.get(field) != expected_ip.get(field):
            mismatches.append(f"ip.{field}: expected {expected_ip.get(field)!r}, got {actual_ip.get(field)!r}")

    if mismatches:
        return False, "; ".join(mismatches)
    return True, "Target interface matches intended config."


def main():
    run_id = get_current_run_id()
    print(f"[{run_id}] VALIDATING...")

    before = load_snapshot("pre", run_id)
    after = load_snapshot("post", run_id)

    after_flat = flatten_interfaces(after)
    ok, message = validate_target(after_flat)
    print(f"  Target check: {'PASS' if ok else 'FAIL'} - {message}")

    diff = diff_trees(before, after)
    diff_path = OUTPUT_DIR / f"{run_id}_diff.json"
    diff_path.write_text(json.dumps(diff, indent=2))

    print(f"\n  Added interfaces:   {diff['added'] or 'none'}")
    print(f"  Removed interfaces: {diff['removed'] or 'none'}")
    print(f"  Changed interfaces: {diff['changed'] or 'none'}")
    print(f"\n  Diff report saved -> {diff_path}")

    expected_changed = {f"Loopback{LOOPBACK_ID}"}
    unexpected = (set(diff["changed"]) | set(diff["added"])) - expected_changed

    if not ok:
        print("\nRESULT: FAILED - target interface did not land as intended.")
        sys.exit(1)
    elif unexpected:
        print(f"\nRESULT: WARNING - unintended side effects detected on: {sorted(unexpected)}")
        sys.exit(2)
    else:
        print("\nRESULT: SUCCESS - change applied as intended, no unintended side effects.")


if __name__ == "__main__":
    main()