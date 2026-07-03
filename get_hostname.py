from ncclient.xml_ import to_ele
from netconf_client import connect
import xml.etree.ElementTree as ET

hostname_filter = to_ele("""
<filter xmlns="urn:ietf:params:xml:ns:netconf:base:1.0">
    <native xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-native">
        <hostname/>
    </native>
</filter>
""")

with connect() as m:
    response = m.get_config(
        source="running",
        filter=hostname_filter
    )

    xml_data = response.data_xml

    # Parse XML
    root = ET.fromstring(xml_data)

    # Find hostname (namespace-safe approach)
    hostname = root.find(".//{http://cisco.com/ns/yang/Cisco-IOS-XE-native}hostname")

    print("HOSTNAME:", hostname.text)