#!/home/vaibhav-dubey/netauto/.venv/bin/python
import time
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
        "bgp_network": "network 1.1.1.1 mask 255.255.255.255",
    },
    {
        "device_type": "cisco_ios",
        "host": "192.168.122.12",
        "username": "admin",
        "password": "admin123",
        "bgp_network": "network 2.2.2.2 mask 255.255.255.255",
    },
]

for dev in devices:
    network_cmd = dev.pop("bgp_network")
    with ConnectHandler(**dev) as conn:
        hostname = conn.find_prompt()
        config_commands = [
            "router bgp 65000",
            network_cmd,
        ]
        conn.send_config_set(config_commands)
        conn.save_config()
        print(f"Configured '{network_cmd}' and saved config on {hostname}")

print("\nWaiting 5 seconds for BGP update propagation...\n")
time.sleep(5)

for dev in devices:
    with ConnectHandler(**dev) as conn:
        hostname = conn.find_prompt()
        bgp_table = conn.send_command("show ip bgp")
        print(f"=== {hostname} ({dev['host']}) - BGP Table ===\n{bgp_table}\n")
