from ncclient.xml_ import to_ele
from netconf_client import connect
import xml.etree.ElementTree as ET
import json

state_filter = to_ele("""
<filter xmlns="urn:ietf:params:xml:ns:netconf:base:1.0">
    <interfaces-state xmlns="urn:ietf:params:xml:ns:yang:ietf-interfaces"/>
</filter>
""")

with connect() as m:
    response = m.get(filter=state_filter)

    xml_data = response.data_xml
    root = ET.fromstring(xml_data)

    ns = {
        "if": "urn:ietf:params:xml:ns:yang:ietf-interfaces"
    }

    interfaces = []

    for iface in root.findall(".//if:interface", ns):
        name = iface.find("if:name", ns)
        admin = iface.find("if:admin-status", ns)
        oper = iface.find("if:oper-status", ns)

        interfaces.append({
            "name": name.text if name is not None else None,
            "admin_status": admin.text if admin is not None else None,
            "oper_status": oper.text if oper is not None else None
        })

print(json.dumps(interfaces, indent=2))