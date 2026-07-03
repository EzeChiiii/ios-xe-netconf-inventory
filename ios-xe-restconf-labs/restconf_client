import requests
import urllib3
from config import HOST, USERNAME, PASSWORD, HEADERS

# Lab environment uses a self-signed cert, so we silence the warning
# that verify=False would otherwise print on every request.
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


def get(url):
    """Read-only GET. Returns parsed JSON, or {} if the resource doesn't exist (404)."""
    response = requests.get(
        url,
        auth=(USERNAME, PASSWORD),
        headers=HEADERS,
        verify=False
    )
    if response.status_code == 404:
        return {}
    response.raise_for_status()
    return response.json()


def put(url, payload):
    """Create or fully replace a resource."""
    response = requests.put(
        url,
        json=payload,
        auth=(USERNAME, PASSWORD),
        headers=HEADERS,
        verify=False
    )
    return response


def patch(url, payload):
    """Partially update a resource (merge, not replace)."""
    response = requests.patch(
        url,
        json=payload,
        auth=(USERNAME, PASSWORD),
        headers=HEADERS,
        verify=False
    )
    return response


def delete(url):
    """Delete a resource."""
    response = requests.delete(
        url,
        auth=(USERNAME, PASSWORD),
        headers={"Accept": HEADERS["Accept"]},
        verify=False
    )
    return response