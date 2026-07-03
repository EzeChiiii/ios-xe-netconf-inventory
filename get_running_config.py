from netconf_client import connect

with connect() as m:
    config = m.get_config(source="running")

    xml_data = config.data_xml

    with open("outputs/running_config.xml", "w") as f:
        f.write(xml_data)

    print("Saved running config to outputs/running_config.xml")