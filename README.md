# IOS XE NETCONF Interface Inventory Tool

A Python-based network automation project that uses **NETCONF and YANG models** to extract, correlate, and normalize real-time interface data from Cisco IOS XE devices.

This project demonstrates how to move beyond CLI-based network management into **model-driven programmability** using structured APIs.

---

## 🚀 What This Project Does

This tool connects to a Cisco IOS XE device and:

- Establishes a NETCONF session over SSH
- Retrieves interface configuration data (YANG model)
- Retrieves interface operational state (ietf-interfaces)
- Merges configuration + state into a unified inventory model
- Outputs structured JSON for automation and analysis

---

## 🧠 Key Concepts Demonstrated

- NETCONF protocol (ncclient)
- YANG data models (Cisco IOS XE + IETF)
- XML parsing in Python
- Data normalization (config + state correlation)
- Network inventory modeling
- Structured automation workflows

---

## 📡 Data Sources

| Type | YANG Model | Purpose |
|------|------------|--------|
| Configuration | Cisco-IOS-XE-native | Interface definitions |
| Operational State | ietf-interfaces | Real-time interface status |

---



## 🛠️ Installation
git clone https://github.com/<your-username>/ios-xe-netconf-inventory.git
cd ios-xe-netconf-inventory

python -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt

## ▶️ Usage

python get_inventory.py

This will:

Connect to the IOS XE device
Collect interface data
Merge config and state
Print and save JSON output

## 🌐 Network Environment

This project was tested using:

Cisco IOS XE Catalyst 8000v (DevNet Sandbox)
NETCONF enabled (port 830)
YANG-based model-driven APIs
🎯 Learning Outcomes

This project demonstrates:

How modern network devices expose structured APIs
How to replace CLI scraping with model-driven telemetry
How to build reusable network data pipelines
How config vs operational state can be correlated programmatically
🔥 Why This Matters

Traditional network automation relies on CLI parsing and SNMP polling.

This project shows a modern approach:

Use structured YANG models via NETCONF to build reliable, API-driven network automation systems.

📌 Future Improvements
Add RESTCONF version for comparison
Build CLI interface (argparse)
Add interface change detection (diff engine)
Expand to routing and VLAN inventory
Convert into reusable Python packa

👤 Author

Network Automation Engineer (in training)
Focused on IOS XE programmability, NETCONF, and infrastructure automation

## RESTCONF vs NETCONF Comparison

This repo originally focused on NETCONF for IOS-XE automation. To better
understand model-driven automation, I implemented the same core workflows
using RESTCONF as well, located in `ios-xe-restconf-labs/`.

| | NETCONF (root of repo) | RESTCONF (`ios-xe-restconf-labs/`) |
|---|---|---|
| Transport | SSH | HTTPS |
| Data format | XML | JSON |
| Auth | SSH credentials | HTTP Basic Auth (per request) |
| Data model | YANG (`Cisco-IOS-XE-native`) | Same YANG models, exposed as REST endpoints |
| Client library | `ncclient` | `requests` |

### What's in `ios-xe-restconf-labs/`

- `restconf_client.py` — shared `get`/`put`/`patch`/`delete` helpers, same
  role as `netconf_client.py` plays for the NETCONF scripts
- `config.py` — connection details (router IP, credentials, headers)
- `get_hostname.py`, `get_interfaces.py` — read-only inventory pulls
- `create_loopback.py`, `modify_loopback.py`, `delete_loopback.py` —
  full CRUD lifecycle for a Loopback interface via RESTCONF

### Change Management: Pre & Post Validation

Also added a change-management workflow that wraps a config push with
before/after validation, so every change leaves an audit trail instead
of just "trust me, it worked":

- `target_config.py` — defines what's being changed and to what value
- `snapshot_utils.py` — shared snapshot/diff helpers
- `pre_check.py` — snapshots the full interface tree before the change
- `apply_change.py` — pushes the change via RESTCONF PUT
- `post_check.py` — snapshots the interface tree after the change
- `validate_change.py` — confirms the target landed with the exact
  intended values, and diffs the full tree to flag any unintended
  side effects elsewhere on the device

Run order:
\`\`\`bash
cd ios-xe-restconf-labs
python pre_check.py
python apply_change.py
python post_check.py
python validate_change.py
\`\`\`

Each run is tagged with a timestamp-based run ID, and snapshots +
a diff report are saved to `outputs/` for auditability.
