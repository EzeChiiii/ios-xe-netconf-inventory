"""
snapshot_utils.py
------------------
Shared helpers for the change management scripts (pre_check.py, post_check.py,
validate_change.py). Same role as config.py / restconf_client.py: a shared
module that the single-purpose scripts import from, so the logic only lives
in one place.

Handles:
- where snapshots get saved
- how a "run" (a pre/post pair) is tracked across separate script executions
- comparing two interface-tree snapshots
"""

import json
from datetime import datetime, timezone
from pathlib import Path

OUTPUT_DIR = Path(__file__).resolve().parent.parent / "outputs"
CURRENT_RUN_FILE = OUTPUT_DIR / ".current_run"


def new_run_id():
    """Generate a fresh timestamp-based ID and remember it as the active run."""
    run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    CURRENT_RUN_FILE.write_text(run_id)
    return run_id


def get_current_run_id():
    """Read back whichever run_id pre_check.py most recently created."""
    if not CURRENT_RUN_FILE.exists():
        raise FileNotFoundError(
            "No active run found. Run pre_check.py first — it creates the "
            "run ID that post_check.py and validate_change.py rely on."
        )
    return CURRENT_RUN_FILE.read_text().strip()


def save_snapshot(data, label, run_id):
    """Save a snapshot (e.g. label='pre' or label='post') for the given run."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    path = OUTPUT_DIR / f"{run_id}_{label}.json"
    path.write_text(json.dumps(data, indent=2))
    return path


def load_snapshot(label, run_id):
    path = OUTPUT_DIR / f"{run_id}_{label}.json"
    if not path.exists():
        raise FileNotFoundError(
            f"No '{label}' snapshot found for run {run_id} at {path}. "
            f"Did you run the corresponding check script first?"
        )
    return json.loads(path.read_text())


def flatten_interfaces(tree):
    """
    Turns {"Cisco-IOS-XE-native:interface": {"Loopback": [...], "GigabitEthernet": [...]}}
    into {"Loopback200": {...}, "GigabitEthernet1": {...}, ...} for easy comparison.
    """
    flat = {}
    root = tree.get("Cisco-IOS-XE-native:interface", tree)
    if not isinstance(root, dict):
        return flat
    for iface_type, entries in root.items():
        if isinstance(entries, list):
            for entry in entries:
                name = entry.get("name", "?")
                flat[f"{iface_type}{name}"] = entry
        elif isinstance(entries, dict):
            name = entries.get("name", "?")
            flat[f"{iface_type}{name}"] = entries
    return flat


def diff_trees(before, after):
    """
    Compares two interface-tree snapshots. Reports which top-level interface
    entries were added, removed, or changed.
    """
    before_flat = flatten_interfaces(before)
    after_flat = flatten_interfaces(after)

    before_keys = set(before_flat)
    after_keys = set(after_flat)

    return {
        "added": sorted(after_keys - before_keys),
        "removed": sorted(before_keys - after_keys),
        "changed": sorted(
            key for key in before_keys & after_keys
            if before_flat[key] != after_flat[key]
        ),
    }