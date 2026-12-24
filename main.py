import requests
#makes request libraries available in our program 
import time #will help to measure the response time of websites
from urllib.parse import urlparse
#color 
from colorama import Fore,Style,init
init(autoreset=True)

def validate_url(url):
    parsed_url = urlparse(url)
    if parsed_url.scheme in ("http", "https") and parsed_url.hostname:
        return True
    else:
        return False

print(Fore.CYAN + Style.BRIGHT + "=" * 45)
print(Fore.CYAN + "       WEBSITE STATUS CHECKER")
print(Fore.CYAN + Style.BRIGHT + "=" * 45)
print()

def check_website(url):
    start_time = time.time()
    try:
        response = requests.get(url, timeout = 10)
        end_time = time.time()
        response_time = end_time - start_time
        website_data = {
            "url": url,
            "status_code": response.status_code,
            "response_time": response_time,
            "successful": 200  <= response.status_code < 300
        }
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
    except requests.exceptions.RequestException:
        print(Fore.RED + "✗ Unable to reach the website.")
        return None
total_checked = 0
successful_responses = 0
website_results = [] 

while True:
    print(Style.BRIGHT + "Website Checker is Running")
    #Accept user url
    url = input("Enter website url: ")

    # Error Handling
    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    if validate_url(url):
        total_checked += 1 
        result = check_website(url)
        if result is not None:
            website_results.append(result)

            if result["successful"]:
                successful_responses += 1
    else:
        print(Fore.RED + "Invalid URL. Please enter a valid website address.")  

    choice = input(Style.BRIGHT + "Check another website? (yes/no): ").lower()
    if choice == "no":
        break    
print("Thank you for using website Status Checker.")
print(f"Total Searches: {total_checked}")
print(f"Successful Responses: {successful_responses}")
print(f"Unsuccessful Checks: {total_checked- successful_responses}")

#================================================================
# REPORTS (FILE HANDLING)
#===============================================================

with open("website_report.txt", "w") as file:
    file.write("WEBSITE STATUS CHECKER REPORT\n")
    file.write("===================================\n")
    file.write(f"Total Websites checked: {total_checked}\n")
    file.write(f"Successful Responses {successful_responses}\n")
    file.write(f"Unsuccessful Checks: {total_checked - successful_responses}\n")
    for website in website_results:
        file.write(f"Website: {website["url"]}\n")
        file.write(f"Status Code: {website['status_code']}\n")
        file.write(f"Response Time: {website['response_time']:.2f} seconds\n")
        file.write(f"Successful: {website['successful']}\n")
        file.write("---------------------------------------------\n")


