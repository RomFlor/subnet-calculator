# Subnet Calculator

A Python subnet calculator built for Network+ students and network engineers.

## Features
- Calculates subnet mask, wildcard mask, broadcast address
- Shows first and last usable host
- Displays total and usable host count
- Identifies IP class and type (public/private)
- Shows binary representation of IP and mask
- Explains step by step how each calculation works
- Converts between CIDR and dotted decimal

## Usage
python3 calculator.py

## Example Output
IP Address:      192.168.1.0
Network Address: 192.168.1.0
Subnet Mask:     255.255.255.0
Wildcard Mask:   0.0.0.255
CIDR Prefix:     /24
Broadcast:       192.168.1.255
First Host:      192.168.1.1
Last Host:       192.168.1.254
Usable Hosts:    254
IP Class:        Class C
IP Type:         Private

## What it teaches
- How CIDR notation works
- Binary AND operations for network addressing
- How subnet masks are calculated from prefix length
- Difference between network, broadcast and host addresses
- IP address classes and private ranges

## Technologies
- Python 3
- ipaddress module
- colorama

## Legal Notice
This tool is for educational purposes only.
