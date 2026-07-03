from ncclient.xml_ import to_ele
from netconf_client import connect
import xml.etree.ElementTree as ET
import json

interfaces_filter = to_ele("""
<filter xmlns="urn:ietf:params:xml:ns:netconf:base:1.0">
    <native xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-native">
        <interface/>
    </native>
</filter>
""")

with connect() as m:
    response = m.get_config(
        source="running",
        filter=interfaces_filter
    )

    xml_data = response.data_xml
    root = ET.fromstring(xml_data)

    ns = {"xe": "http://cisco.com/ns/yang/Cisco-IOS-XE-native"}

    interfaces = []

    for intf in root.findall(".//xe:interface/*", ns):
        for child in intf:
            if child.tag.endswith("name"):
                interfaces.append({
                    "type": intf.tag.split("}")[1],
                    "name": child.text
                })

    # Print for quick view
    print(json.dumps(interfaces, indent=2))

    # Save to file
    with open("outputs/interfaces.json", "w") as f:
        json.dump(interfaces, f, indent=2)

    print("\nSaved to outputs/interfaces.json")