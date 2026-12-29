#!/home/vaibhav-dubey/netauto/.venv/bin/python
import paramiko
from netmiko import ConnectHandler

paramiko.Transport._preferred_kex = (
    "diffie-hellman-group14-sha1",
    "diffie-hellman-group1-sha1",
) + paramiko.Transport._preferred_kex

devices = [
    {
        "device_type": "cisco_ios",
        "host": "192.168.122.11",
        "username": "admin",
        "password": "admin123",
    },
    {
        "device_type": "cisco_ios",
        "host": "192.168.122.12",
        "username": "admin",
        "password": "admin123",
    },
]

for dev in devices:
    with ConnectHandler(**dev) as conn:
        hostname = conn.find_prompt()
        summary = conn.send_command("show ip bgp summary")
        routes = conn.send_command("show ip bgp")
        print(f"=== {hostname} ({dev['host']}) - BGP Summary ===\n{summary}\n")
        print(f"=== {hostname} ({dev['host']}) - BGP Table ===\n{routes}\n")
