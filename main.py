import requests
import time 
import argparse
import json
from colorama import Fore,Style,init
init(autoreset=True)
from urllib.parse import urlparse
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
REPORTS_DIR = BASE_DIR / "reports"
HISTORY_FILE = BASE_DIR / "scan_history.json"

SECURITY_HEADERS = {
    "Strict-Transport-Security": "Enforces HTTPS connections",
    "Content-Security-Policy": "Controls which resources a browser can load",
    "X-Frame-Options": "Helps protect against clickjacking",
    "X-Content-Type-Options": "Helps prevent MIME-type sniffing",
    "Referrer-Policy": "Controls referrer information sent by browsers"
}

parse = argparse.ArgumentParser(
    description = "A command-line tool for checking website availabilty and response performance."
)
parse.add_argument(
    "url",
    nargs="?",
    help="Website URL to check"
)
parse.add_argument(
    "--version",
    action ="version",
    version = "Website Status Checker 1.0.0"
)
parse.add_argument(
    "--header",
    action = "store_true",
    help = "Display HTTP response headers"
)
parse.add_argument(
    "-o",
    "--output",
    action = "store_true",
    help = "Save the scan report "
)
parse.add_argument(
    "-t",
    "--timeout",
    type = int,
    default= 10,
    help = "Set the request timeout in seconds(default: 10)"
)
parse.add_argument(
    "--history",
    action = "store_true",
    help = "Display previous scan history and statistics"
)
parse.add_argument(
    "--limit",
    type = int,
    default =10,
    help = "Limit the number of recent scans displayed in history (default: 10)"
)

args = parse.parse_args()

def validate_url(url):
    parsed_url = urlparse(url)
    if parsed_url.scheme in ("http", "https") and parsed_url.hostname:
        return True
    else:
        return False

def analyze_security_headers(headers):
    header_results = {}

    for header, description in SECURITY_HEADERS.items():
        if header in headers:
            header_results[header] = {
                "present": True,
                "value": headers[header],
                "description": description
            }
        else:
            header_results[header] = {
                "present": False,
                "value": None,
                "description": description
            }
        return header_results

def display_security_header(header_results):
    print("\n==============SECURITY HEADERS ANALYSIS=============")
    for header, details in header_results.items():
        if details["present"]:
            print(Fore.GREEN + f"[+] {header}: PRESENT")
        else:
            print(Fore.RED + f"[-] {header}: MISING")
        print(Fore.WHITE + F"   Purpose: {details['description']}")
    print("=" * 48)   

def display_banner():
    banner_color = Fore.CYAN + Style.BRIGHT

    print(banner_color + "=" * 54)
    print(banner_color + " __        _______ ____  ____  _____ ____ ___  _   _")
    print(banner_color + " \\ \\      / / ____| __ )|  _ \\| ____/ ___/ _ \\| \\ | |")
    print(banner_color + "  \\ \\ /\\ / /|  _| |  _ \\| |_) |  _|| |  | | | |  \\| |")
    print(banner_color + "   \\ V  V / | |___| |_) |  _ <| |__| |__| |_| | |\\  |")
    print(banner_color + "    \\_/\\_/  |_____|____/|_| \\_\\_____\\____\\___/|_| \\_|")
    print(banner_color + "=" * 54)

    print(banner_color + "        WEB RECONNAISSANCE & CONNECTIVITY TOOL")
    print(banner_color + "                    VERSION 1.0.0")
    print(banner_color + "=" * 54)
    print(Style.RESET_ALL)
def load_history():
    try:
        with open(HISTORY_FILE, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return{
            "total_scans": 0,
            "successful_scans": 0,
            "failed_scans": 0,
            "history": []

        }   

def save_history(data):
    with open(HISTORY_FILE, "w") as file:
        json.dump(data,file,indent = 4)

def record_scan(data, result):
    data["total_scans"] += 1
    scan_id = data["total_scans"]
    result["scan_id"] = scan_id
    result["timestamp"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    if result["successful"]:
        data["successful_scans"] += 1
    else:
        data["failed_scans"] += 1
    data["history"].append(result)
    save_history(data)    
    return scan_id

def display_statistics(data):
    print(Fore.CYAN + Style.BRIGHT)
    print("\n========== SCAN STATISTICS ==========")

    print(f"Total scans: {data['total_scans']}")
    print(f"Successful scans: {data['successful_scans']}")
    print(f"Failed scans: {data['failed_scans']}")
    if data["total_scans"] > 0:
        success_rate = (data["successful_scans"] / data["total_scans"]) * 100
    else:
        success_rate = 0
    print(f"Success Rate: {success_rate:.1f}%")

    print("=" * 38)
    print(Style.RESET_ALL)

def display_history(data, limit):
    display_statistics(data)

    print("\n==================== RECENT SCANS ====================")

    if not data["history"]:
        print("No scan history available.")
        return

    recent_scans = data["history"][-limit:]

    for scan in reversed(recent_scans):

        scan_id = scan.get("scan_id", "Unknown")
        timestamp = scan.get("timestamp", "Unknown")

        print(f"\nScan ID: WR-{scan_id}")
        print(f"URL: {scan['url']}")
        print(f"Date: {timestamp}")

        status = "SUCCESS" if scan["successful"] else "FAILED"
        print(f"Status: {status}")

    print("=" * 55)

def validate_limit(limit):
    if limit <= 0:
        return False
    return True
   
def generate_report(result,scan_id):
    REPORTS_DIR.mkdir(parents=True,exist_ok=True)
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = REPORTS_DIR / f"WR-{scan_id}_{result['url'].replace('https://', '').replace('http://', '').replace('/', '_')}_{timestamp}.txt"
    with open(filename,"w") as file:
        file.write("==========================================\n")
        file.write("             WEBRECON SCAN REPORT\n")
        file.write("===========================================\n")
        file.write(f"Scan ID: WR-{scan_id}\n")
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file.write(f"Date and Time: {timestamp}\n")
        file.write(f"Target URL: {result['url']}\n")
        file.write("-----------------------------------------------------\n")
        file.write("RECONNAISSANCE RESULTS\n")
        file.write("------------------------------------------------------\n")

        file.write(f"HTTP Status Code: {result['status_code']}\n")
        if result["status_code"] is not None:
            if 200 <= result["status_code"] < 300:
                classification = "SUCCESS"
            elif 300 <= result["status_code"] < 400:
                classification = "REDIRECTION"
            elif 400 <= result["status_code"] < 500:
                classification = "CLIENT ERROR"
            else:
                classification = "SERVER ERROR"
        else:
            classification = "NO RESPONSE"
        file.write(f"Response Classification: {classification}\n")
        
        if result["status_code"] is not None:
            file.write("Website Reachability: REACHABLE\n")
        else:
            file.write("Website Reachability: UNREACHABLE\n")

        if result["response_time"] is not None:
            file.write(f"Response Time: {result['response_time']:.2f} seconds\n")
        else:
            file.write("Response Time: Not Available\n")

        if "error" in result:
            file.write(f"Error: {result['error']}\n")

        file.write("\nSECURITY HEADER ANALYSIS\n")
        file.write("--------------------------------------------------\n")

        for header, details in result.get("security_headers", {}).items():
            if details["present"]:
                status = "PRESENT"
            else:
                status = "MISSING"
            file.write(f"{header}: {status}\n")
            file.write(f"Purpose: {details['description']}\n")

            if details["present"]:
                file.write(f"Value: {details['value']}\n")
            file.write("\n")
        file.write("------------------------------------------------\n")
        file.write("Report generated by WEBRECON\n")
        file.write("Web Reconnaissance & Connectivity Tool\n")
        file.write("====================================================\n")
    print(f"Generating report for scan {scan_id}...")   
    print(Fore.GREEN + f"[+] Report Saved: {filename}")


scan_data = load_history()
if args.history:
    if not validate_limit(args.limit):
        print(Fore.RED + "Invalid limit. Please enter a positive number.")
        exit()
    display_banner()
    display_history(scan_data, args.limit)
    exit()
if not args.header:
    display_banner()

def check_website(url):
    start_time = time.time()
    try:
        response = requests.get(url, timeout = args.timeout)
        headers = response.headers
        header_results = analyze_security_headers(headers)
        end_time = time.time()
        response_time = end_time - start_time
        website_data = {
                    "url": url,
                    "status_code": response.status_code,
                    "response_time": response_time,
                    "successful": 200  <= response.status_code < 300,
                    "security_headers": header_results
                }
        if args.header:
            print("\n================== HTTP RESPONSE HEADERS ==============")
            for header, value in headers.items():
                print(f"{header}: {value}")
            print("=" * 45)
        if args.header:
            return website_data
        print(f"Status Code: {response.status_code}")
        print(f"Response Time: {response_time: 2f} seconds")

        #Status
        if 200 <= response.status_code < 300:
            print(Fore.GREEN + "✓ Website responded successfully!")
        elif response.status_code == 404:
            print(Fore.YELLOW + "⚠ Page Not Found")
        else:
            print(Fore.RED + f"✗ HTTP Error: {response.status_code}")
        #Speed 
        if response_time < 1:
            print(Fore.GREEN + "Connection Speed: Fast")
        elif response_time <= 3:
            print(Fore.YELLOW + "Connection Speed: Moderate")
        else:
            print(Fore.RED + "Connection Speed: Slow")

        return website_data
    except requests.exceptions.RequestException as error:
        print(Fore.RED + "✗ Unable to reach the website.")
        website_data = {
            "url": url,
            "status_code":None,
            "response_time": None,
            "successful": False,
            "error": str(error)
        }
        return website_data
total_checked = 0
successful_responses = 0
website_results = [] 

url = args.url
# Error Handling
if not url.startswith(("http://", "https://")):
    url = "https://" + url

if validate_url(url):
    if args.header:
        check_website(url)
    else:
        total_checked += 1 
        result = check_website(url)
        if "security_headers" in result:
            display_security_header(result["security_headers"])
        scan_id = record_scan(scan_data,result)
        website_results.append(result)
        if args.output:
            generate_report(result,scan_id)

        if result["successful"]:
            successful_responses += 1
else:
    print(Fore.RED + "Invalid URL. Please enter a valid website address.")   


print("Thank you for using WEBRECON.")
if not args.header:
    display_statistics(scan_data)
