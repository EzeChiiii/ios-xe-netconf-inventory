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

## 📦 Output Example

```json
{
  "GigabitEthernet1": {
    "type": "GigabitEthernet",
    "name": "1",
    "admin_status": "up",
    "oper_status": "up"
  },
  "Loopback0": {
    "type": "Loopback",
    "name": "0",
    "admin_status": "up",
    "oper_status": "up"
  }
}


## 🛠️ Installation
git clone https://github.com/<your-username>/ios-xe-netconf-inventory.git
cd ios-xe-netconf-inventory

python -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt

▶️ Usage

python get_inventory.py

This will:

Connect to the IOS XE device
Collect interface data
Merge config and state
Print and save JSON output

🌐 Network Environment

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
