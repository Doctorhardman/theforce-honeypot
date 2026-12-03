# TheForce — WiFi Pineapple TCP Honeypot

## Overview
A cybersecurity lab project using a WiFi Pineapple Mark VII and Kali Linux. A Python TCP honeypot accepts connections, displays a custom banner, and records connection metadata.

## Lab Architecture
- Device: WiFi Pineapple Mark VII
- Operating system: OpenWrt 21.02.1
- Testing machine: Kali Linux
- Language: Python 3
- Scanner: Nmap
- Service: TCP port 2222

## Features
- Accepts incoming TCP connections.
- Displays the banner: TheForce lab service
- Records UTC timestamps.
- Records source and destination IP addresses and ports.
- Logs connection attempts in JSON Lines format.
- Does not collect passwords or credentials.

## Testing
Nmap command:
sudo nmap -sV -p 2222 172.16.42.1

The service was reachable on the private lab network while running. Nmap received the custom banner but did not identify the service with certainty.

## Results
- 37 valid JSON records.
- 37 connection_attempt events.
- One unique source IP: the Kali test machine.
- All records contained the six required fields.

A sanitized example is included. The original log is excluded because it contains private network information.

## Skills Demonstrated
- Python socket programming
- TCP networking
- Nmap reconnaissance
- Netcat testing
- JSON logging and validation
- Linux administration
- Network troubleshooting
- Security event analysis

## Security Notes
This is an educational lab project, not a production security system. It was tested on a private network and should not be exposed publicly without appropriate isolation and security controls.

## Future Improvements
- Build a connection monitoring dashboard.
- Add connection-rate analysis and alerts.
- Generate automated log summaries.
- Integrate events with a SIEM platform.
