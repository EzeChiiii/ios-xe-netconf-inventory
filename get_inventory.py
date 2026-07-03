from ncclient.xml_ import to_ele
from netconf_client import connect
import xml.etree.ElementTree as ET
import json

# ----------------------------
# 1. CONFIG (from native model)
# ----------------------------
config_filter = to_ele("""
<filter xmlns="urn:ietf:params:xml:ns:netconf:base:1.0">
    <native xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-native">
        <interface/>
    </native>
</filter>
""")

# ----------------------------
# 2. STATE (operational data)
# ----------------------------
state_filter = to_ele("""
<filter xmlns="urn:ietf:params:xml:ns:netconf:base:1.0">
    <interfaces-state xmlns="urn:ietf:params:xml:ns:yang:ietf-interfaces"/>
</filter>
""")

with connect() as m:

    # Get CONFIG
    config_xml = m.get_config(source="running", filter=config_filter)
    config_root = ET.fromstring(config_xml.data_xml)

    # Get STATE
    state_xml = m.get(filter=state_filter)
    state_root = ET.fromstring(state_xml.data_xml)

    # namespaces
    ns_native = {"xe": "http://cisco.com/ns/yang/Cisco-IOS-XE-native"}
    ns_state = {"if": "urn:ietf:params:xml:ns:yang:ietf-interfaces"}

    inventory = {}

    # ----------------------------
    # Build CONFIG map
    # ----------------------------
    for iface in config_root.findall(".//xe:interface/*", ns_native):
        for child in iface:
            if child.tag.endswith("name"):
                name = f"{iface.tag.split('}')[1]}{child.text}"

                inventory[name] = {
                    "type": iface.tag.split('}')[1],
                    "name": child.text,
                    "admin_status": None,
                    "oper_status": None,
                    "description": None
                }

    # ----------------------------
    # Merge STATE data
    # ----------------------------
    for iface in state_root.findall(".//if:interface", ns_state):
        name = iface.find("if:name", ns_state)
        admin = iface.find("if:admin-status", ns_state)
        oper = iface.find("if:oper-status", ns_state)

        if name is not None:
            key = name.text

            if key not in inventory:
                inventory[key] = {}

            inventory[key]["admin_status"] = admin.text if admin is not None else None
            inventory[key]["oper_status"] = oper.text if oper is not None else None

# ----------------------------
# OUTPUT
# ----------------------------
print(json.dumps(inventory, indent=2))