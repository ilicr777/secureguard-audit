import requests
import sys
import ssl
import socket
from datetime import datetime
from urllib.parse import urlparse

# Colori per il terminale
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    GREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'

def print_banner():
    print(f"{Colors.BLUE}{Colors.BOLD}")
    print("""
   _____                            
  / ____|                          
 | (___   ___  ___ _   _ _ __ ___  
  \___ \ / _ \/ __| | | | '__/ _ \ 
  ____) |  __/ (__| |_| | | |  __/ 
 |_____/ \___|\___|\__,_|_|  \___| 
                                   
    GUARD AUDIT TOOL v1.0
    Created by Nexus
    """)
    print(f"{Colors.ENDC}")

def analyze_headers(url):
    print(f"{Colors.HEADER}[*] Starting Analysis on: {url}{Colors.ENDC}\n")
    
    try:
        response = requests.get(url, timeout=10)
        headers = response.headers
        
        # Lista delle Security Headers da controllare
        security_headers = [
            "Strict-Transport-Security",
            "X-Frame-Options",
            "X-Content-Type-Options",
            "Content-Security-Policy",
            "X-XSS-Protection",
            "Referrer-Policy"
        ]

        print(f"{Colors.BOLD}--- Security Headers Report ---{Colors.ENDC}")
        
        score = 0
        for header in security_headers:
            if header in headers:
                print(f"[{Colors.GREEN}✔{Colors.ENDC}] {header}: {Colors.GREEN}Found{Colors.ENDC}")
                score += 1
            else:
                print(f"[{Colors.FAIL}✘{Colors.ENDC}] {header}: {Colors.FAIL}Missing{Colors.ENDC}")
        
        print(f"\n{Colors.BOLD}Score: {score}/{len(security_headers)}{Colors.ENDC}")
        if score == len(security_headers):
            print(f"{Colors.GREEN}Excellent! The site is well hardened.{Colors.ENDC}")
        elif score > 3:
            print(f"{Colors.WARNING}Good, but needs improvement.{Colors.ENDC}")
        else:
            print(f"{Colors.FAIL}Critical: Many security headers are missing.{Colors.ENDC}")

    except Exception as e:
        print(f"{Colors.FAIL}[!] Error analyzing URL: {e}{Colors.ENDC}")

def check_ssl(url):
    print(f"\n{Colors.BOLD}--- SSL Certificate Check ---{Colors.ENDC}")
    parsed_url = urlparse(url)
    hostname = parsed_url.netloc
    
    try:
        context = ssl.create_default_context()
        with socket.create_connection((hostname, 443)) as sock:
            with context.wrap_socket(sock, server_hostname=hostname) as ssock:
                cert = ssock.getpeercert()
                expiry_date = dict(x[0] for x in cert['subject'])
                print(f"[{Colors.GREEN}✔{Colors.ENDC}] SSL is Active")
                print(f"[{Colors.BLUE}ℹ{Colors.ENDC}] Issued To: {hostname}")
                # Qui si potrebbe espandere per vedere la data di scadenza
    except Exception as e:
        print(f"[{Colors.FAIL}✘{Colors.ENDC}] SSL Error: {e}")

if __name__ == "__main__":
    print_banner()
    target = input("Enter target URL (e.g., https://google.com): ")
    if not target.startswith("http"):
        target = "https://" + target
    
    analyze_headers(target)
    check_ssl(target)
    print(f"\n{Colors.HEADER}[*] Audit Completed.{Colors.ENDC}")