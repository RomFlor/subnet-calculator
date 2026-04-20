import ipaddress
import socket
import struct
from colorama import Fore, Style, init

init(autoreset=True)

RED = Fore.RED
GREEN = Fore.GREEN
YELLOW = Fore.YELLOW
CYAN = Fore.CYAN
WHITE = Fore.WHITE
RESET = Style.RESET_ALL

def print_banner():

	print(CYAN + """
	███████╗██╗   ██╗██████╗ ███╗   ██╗███████╗████████╗
	██╔════╝██║   ██║██╔══██╗████╗  ██║██╔════╝╚══██╔══╝
	███████╗██║   ██║██████╔╝██╔██╗ ██║█████╗     ██║
	╚════██║██║   ██║██╔══██╗██║╚██╗██║██╔══╝     ██║
	███████║╚██████╔╝██████╔╝██║ ╚████║███████╗   ██║
	╚══════╝ ╚═════╝ ╚═════╝ ╚═╝  ╚═══╝╚══════╝   ╚═╝
	""")
	print(YELLOW + "     Subnet Calculator v1.0")
	print(YELLOW + "     Network+ Study Tool")
	print(YELLOW + "     Calculate subnet masks, hosts, ranges and more")
	print(RESET)

def calculate_subnet(ip_input):
    try:
        network = ipaddress.ip_network(ip_input, strict=False)
        ip = ipaddress.ip_address(ip_input.split("/")[0])
        network_address = str(network.network_address)
        broadcast = str(network.broadcast_address)
        subnet_mask = str(network.netmask)
        wildcard = str(network.hostmask)
        prefix = network.prefixlen
        total_hosts = network.num_addresses
        usable_hosts = total_hosts -2 if total_hosts > 2 else 0
        first_host = str(network.network_address + 1)
        last_host = str(network.broadcast_address - 1)

        ip_int = int(ip)
        binary_ip = ".".join(f"{int(o):08b}" for o in str(ip).split("."))
        binary_mask = ".".join(f"{int(o):08b}" for o in subnet_mask.split("."))
        if str(ip).startswith("10."):
            ip_type = "Private"
            ip_class = "Class A"
        elif str(ip).startswith("172."):
            ip_type = "Private"
            ip_class = "Class B"
        elif str(ip).startswith("192.168."):
            ip_type = "Private"
            ip_class = "Class C"
        else:
            ip_type = "Public"
            first_octet = int(str(ip).split(".")[0])
            if first_octet <= 126:
                ip_class = "Class A"
            elif first_octet <= 191:
                ip_class = "Class B"
            else:
                ip_class = "Class C"
        print(YELLOW + "\n" + "=" * 55)
        print(GREEN + " SUBNET CALCULATION RESULTS")
        print(YELLOW + "=" * 55)
        print(CYAN + f" IP Address:      {WHITE}{ip}")
        print(CYAN + f" Network Address: {WHITE}{network_address}")
        print(CYAN + f" Subnet Mask:     {WHITE}{subnet_mask}")
        print(CYAN + f" Wildcard Mask:   {WHITE}{wildcard}")
        print(CYAN + f" CIDR Prefix:     {WHITE}/{prefix}")
        print(CYAN + f" Broadcast:       {WHITE}{broadcast}")
        print(CYAN + f" First Host:      {WHITE}{first_host}")
        print(CYAN + f" Last Host:       {WHITE}{last_host}")
        print(CYAN + f" Usable Hosts:    {WHITE}{usable_hosts}")
        print(CYAN + f" Total Addresses: {WHITE}{total_hosts}")
        print(CYAN + f" IP Class:        {WHITE}{ip_class}")
        print(CYAN + f" IP Type:         {WHITE}{ip_type}")
        print(YELLOW + "=" * 55)
        print(CYAN + f" Binary IP:       {WHITE}{binary_ip}")
        print(CYAN + f" Binary Mask:     {WHITE}{binary_mask}")
        print(YELLOW + "=" * 55)
    except ValueError as e:
        print(RED + f"\n[-] Invalid input: {e}")
        print(RED + "[-] Example format: 192.168.1.0/24")
def explain_subnet(ip_input):
    try:
        network = ipaddress.ip_network(ip_input, strict=False)
        prefix = network.prefixlen
        subnet_mask = str(network.netmask)
        print(YELLOW + "\n" + "=" * 55)
        print(GREEN + " HOW IT IS CALCULATED")
        print(YELLOW + "=" * 55)
        print(CYAN + "\n STEP 1 - CIDR prefix to binary")
        print(WHITE + f" /{prefix} means {prefix} bits set to 1, rest set to 0")
        binary = "1" * prefix + "0" * (32 - prefix)
        grouped = ".".join(binary[i:1+8] for i in range(0, 32, 8))
        print(WHITE + f" Binary Mask: {grouped}")
        print(WHITE + f" Decimal:     {subnet_mask}")
        print(CYAN + "\n STEP 2 - Network address")
        print(WHITE + " IP address AND subnet mask = network address")
        ip = ipaddress.ip_address(ip_input.split("/")[0])
        octets = []
        for a, b in zip(str(ip).split("."), subnet_mask.split(".")):
            result = int(a) & int(b)
            print(WHITE + f" {a:>3} AND {b:>3} = {result}")
            octets.append(str(result))
        print(GREEN + f" Network: {'.'.join(octets)}")
        print(CYAN + "\n STEP 3 - Usable hosts")
        host_bits = 32 - prefix
        total = 2 ** host_bits
        usable = total - 2
        print(WHITE + f" Host bits: 32 - {prefix} = {host_bits}")
        print(WHITE + f" Total addresses: 2^{host_bits} = {total}")
        print(WHITE + f" Minus network and broadcast = {usable} usable hosts")
        print(CYAN + "\n STEP 4 - Broadcast address")
        print(WHITE + " Network address + all host bits set to 1")
        print(WHITE + f" = {str(network.broadcast_address)}")
        print(YELLOW + "=" * 55)
    except ValueErrot as e:
        print(RED + f"\n[-] Invalid input: {e}")
def main():
    print_banner()
    while True:
        print(CYAN + "\n[1] Calculate subet")
        print(CYAN + "[2] Calculate + explain how it works")
        print(CYAN + "[3] Exit")
        print(YELLOW + "-" * 55)
        choice = input(WHITE + "\n[?] Select option: ").strip()
        if choice == "1":
            ip_input = input(WHITE + "[?] Enter IP/CIDDR (e.g. 192.168.1.0/24): ").strip()
            calculate_subnet(ip_input)
        elif choice == "2":
            ip_input = input(WHITE + "[?] Enter IP/CIDR (e.g. 192.168.2.0/24): ").strip()
            calculate_subnet(ip_input)
            explain_subnet(ip_input)
        elif choice == "3":
            print(YELLOW + "\n[*] Goodbye!")
            break
        else:
            print(RED + "[-] Invalid choice!")

if __name__ == "__main__":
    main()
