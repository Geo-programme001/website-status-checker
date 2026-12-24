import requests
#makes request libraries available in our program 
import time #will help to measure the response time of websites
from urllib.parse import urlparse

def validate_url(url):
    parsed_url = urlparse(url)
    if parsed_url.scheme in ("http", "https") and parsed_url.hostname:
        return True
    else:
        return False

print("Website Status Checker")
print("Ready to check websites!!!!")

def check_website(url):
    start_time = time.time()
    try:
        response = requests.get(url, timeout = 10)
        end_time = time.time()
        response_time = end_time - start_time
        print(f"Status Code: {response.status_code}")
        print(f"Response Time: {response_time: 2f} seconds")

        #Status
        if response.status_code == 200:
            print("The website works flawlessly")
        elif response.status_code == 404:
            print("Page Not Found")
        else:
            print("Something else Happened.")

        #Speed 
        if response_time < 1:
            print("Connection Speed: Fast")
        elif response_time <= 3:
            print("Connection Speed: Moderate")
        else:
            print("Connection Speed: Slow")

        return 200 <= response.status_code < 300
    except requests.exceptions.RequestException:
        print("Unable to reach the website.")
        return False
total_checked = 0
successful_responses = 0

while True:
    print("Website Checker is Running")
    #Accept user url
    url = input("Enter website url: ")

    # Error Handling
    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    if validate_url(url):
        total_checked += 1 
        result = check_website(url)
        if result:
            successful_responses += 1
    else:
        print("Invalid URL. Please enter a valid website address.")  

    choice = input("Check another website? (yes/no): ").lower()
    if choice == "no":
        break    
print("Thank you for using website Status Checker.")
print(f"Total Searches: {total_checked}")
print(f"Successful Responses: {successful_responses}")
print(f"Unsuccessful Checks: {total_checked- successful_responses}")

#================================================================
# REPORTS (FILE HANDLING)
#===============================================================



