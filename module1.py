
import socket
import ipaddress
import urllib.request
import ssl
from datetime import datetime

# =====================================
# CYBERSECURITY & NETWORKING LAB
# =====================================

report = []

def add_report(text):
    print(text)
    report.append(text)

# 1. CYBERSECURITY FUNDAMENTALS

def cybersecurity_fundamentals():
    add_report("\n========== CYBERSECURITY FUNDAMENTALS ==========")

    add_report("""
CIA TRIAD:

1. Confidentiality:
   Protecting information from unauthorized access.

2. Integrity:
   Maintaining accuracy and consistency of data.

3. Availability:
   Ensuring systems and data are available when needed.

COMMON CYBER THREATS:

1. Phishing
2. Malware
3. Ransomware
4. Password attacks
5. Denial of Service (DoS)

ATTACK SURFACES:

1. Network ports
2. Web applications
3. Operating systems
4. User accounts
""")

# 2. NETWORK INFORMATION

def network_information():
    add_report("\n========== NETWORK INFORMATION ==========")

    hostname = socket.gethostname()

    try:
        local_ip = socket.gethostbyname(hostname)
    except socket.error:
        local_ip = "Unavailable"

    add_report(f"Hostname: {hostname}")
    add_report(f"Local IP Address: {local_ip}")

    add_report("""
NETWORK COMPONENTS:

IP Address:
Identifies a device on a network.

MAC Address:
Physical address of a network interface.

Port:
Identifies a network service.

Common Ports:
20  - FTP Data
21  - FTP
22  - SSH
25  - SMTP
53  - DNS
80  - HTTP
443 - HTTPS
3306 - MySQL
""")

# 3. DNS LOOKUP

def dns_lookup():
    add_report("\n========== DNS LOOKUP ==========")

    domain = input("Enter a domain (example: example.com): ")

    try:
        results = socket.getaddrinfo(domain, None)

        addresses = sorted(set(item[4][0] for item in results))

        for address in addresses:
            add_report(f"{domain} -> {address}")

    except socket.gaierror:
        add_report("DNS lookup failed.")

# 4. CONTROLLED PORT SCANNER

def port_scanner():
    add_report("\n========== PORT SCANNER ==========")

    target = input("Enter authorized private/local IP: ")

    try:
        addresses = sorted(set(
            item[4][0]
            for item in socket.getaddrinfo(target, None)
        ))

        # Only allow loopback/private/link-local targets
        for address in addresses:
            ip = ipaddress.ip_address(address)

            if not (
                ip.is_private or
                ip.is_loopback or
                ip.is_link_local
            ):
                add_report("Public IP scanning is not allowed.")
                return

        ports = [21, 22, 25, 53, 80, 110, 143,
                 443, 3306, 8080]

        add_report(f"Scanning authorized target: {target}")

        for address in addresses:
            add_report(f"\nTarget IP: {address}")

            for port in ports:
                try:
                    sock = socket.socket(
                        socket.AF_INET6 if ":" in address
                        else socket.AF_INET,
                        socket.SOCK_STREAM
                    )

                    sock.settimeout(0.5)

                    result = sock.connect_ex((address, port))

                    if result == 0:
                        add_report(
                            f"Port {port}: OPEN"
                        )
                    else:
                        add_report(
                            f"Port {port}: CLOSED / FILTERED"
                        )

                    sock.close()

                except socket.error:
                    add_report(f"Port {port}: ERROR")

    except socket.gaierror:
        add_report("Invalid hostname or IP address.")

# 5. HTTP / HTTPS INFORMATION

def web_security_check():
    add_report("\n========== HTTP / HTTPS CHECK ==========")

    url = input(
        "Enter URL (example: https://example.com): "
    ).strip()

    if not url.startswith(("http://", "https://")):
        add_report("Please enter a valid HTTP or HTTPS URL.")
        return

    try:
        request = urllib.request.Request(
            url,
            headers={"User-Agent": "CybersecurityLab/1.0"},
            method="HEAD"
        )

        context = ssl.create_default_context()

        with urllib.request.urlopen(
            request, timeout=5, context=context
        ) as response:

            add_report(f"URL: {url}")
            add_report(f"Status Code: {response.status}")
            add_report(f"Protocol: {response.url.split(':')[0]}")

            headers = response.headers

            for header in [
                "Strict-Transport-Security",
                "Content-Security-Policy",
                "X-Content-Type-Options",
                "X-Frame-Options"
            ]:
                value = headers.get(header, "Not found")
                add_report(f"{header}: {value}")

    except Exception as error:
        add_report(f"Connection failed: {error}")

# 6. OSI AND TCP/IP MODELS

def networking_models():
    add_report("\n========== NETWORKING MODELS ==========")

    add_report("""
OSI MODEL (7 LAYERS):

7. Application
6. Presentation
5. Session
4. Transport
3. Network
2. Data Link
1. Physical

TCP/IP MODEL (4 LAYERS):

4. Application
3. Transport
2. Internet
1. Network Access

IMPORTANT PROTOCOLS:

HTTP  - Web communication
HTTPS - Secure web communication
DNS   - Domain name resolution
DHCP  - Automatic IP configuration
TCP   - Reliable communication
UDP   - Connectionless communication
""")

# 7. AUTHENTICATION AND AUTHORIZATION

def authentication_demo():
    add_report("\n========== AUTHENTICATION DEMO ==========")

    username = input("Enter username: ")
    password = input("Enter password: ")

    # Demonstration credentials only
    if username == "admin" and password == "admin123":
        add_report("Authentication successful.")
        add_report("Authorization: Admin access granted.")
    else:
        add_report("Authentication failed.")
        add_report("Access denied.")

# 8. GENERATE PRACTICAL REPORT

def generate_report():
    add_report("\n========== PRACTICAL LAB REPORT ==========")

    add_report(f"Date: {datetime.now()}")

    add_report("""
CONCLUSION:

The Cybersecurity and Networking Fundamentals
practical lab was completed.

The following activities were performed:

1. Studied CIA Triad and cybersecurity threats.
2. Identified network information.
3. Performed DNS lookup.
4. Checked common network ports on an authorized
   private/local target.
5. Examined HTTP/HTTPS security headers.
6. Studied OSI and TCP/IP models.
7. Demonstrated authentication and authorization.

All network testing was restricted to authorized
local/private environments.
""")

    with open(
        "Cybersecurity_Lab_Report.txt",
        "w",
        encoding="utf-8"
    ) as file:
        file.write("\n".join(report))

    print("\nReport generated successfully!")
    print("File: Cybersecurity_Lab_Report.txt")

# MAIN MENU

def main():

    print("\n====================================")
    print(" CYBERSECURITY & NETWORKING LAB")
    print("====================================")

    while True:

        print("""
1. Cybersecurity Fundamentals
2. Network Information
3. DNS Lookup
4. Port Scanner
5. HTTP / HTTPS Security Check
6. OSI and TCP/IP Models
7. Authentication Demo
8. Generate Practical Report
9. Exit
""")

        choice = input("Enter your choice: ")

        if choice == "1":
            cybersecurity_fundamentals()

        elif choice == "2":
            network_information()

        elif choice == "3":
            dns_lookup()

        elif choice == "4":
            port_scanner()

        elif choice == "5":
            web_security_check()

        elif choice == "6":
            networking_models()

        elif choice == "7":
            authentication_demo()

        elif choice == "8":
            generate_report()

        elif choice == "9":
            print("Exiting Cybersecurity Lab...")
            break

        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()