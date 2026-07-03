from netconf_client import connect

with connect() as m:
    print("CONNECTED TO IOS XE NETCONF")
    print("Session ID:", m.session_id)

    print("\nCAPABILITIES:")
    for cap in m.server_capabilities:
        print(cap)