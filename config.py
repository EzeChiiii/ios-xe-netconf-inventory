from dotenv import load_dotenv
import os

load_dotenv()

HOST = os.getenv("NETCONF_HOST")
PORT = os.getenv("NETCONF_PORT")
USERNAME = os.getenv("NETCONF_USER")
PASSWORD = os.getenv("NETCONF_PASS")