#!/usr/bin/env python3

# ==========================================
# RACE CONDITION CHECKER - HOW TO USE
# ==========================================
#
# REQUIREMENTS:
# Python 3 and the requests library.
#
# Install requests if needed:
#
# Windows:
# python -m pip install requests
#
# Linux / Kali / TryHackMe AttackBox:
# python3 -m pip install requests
#
#
# WINDOWS (PowerShell)
# --------------------
# 1. Download the script:
#
# Invoke-WebRequest https://raw.githubusercontent.com/Jaydaleywork/TryHackMe/main/scripts/race-condition.py -OutFile race-condition.py
#
# 2. Run the script:
#
# python race-condition.py
#
#
# LINUX / KALI / TRYHACKME ATTACKBOX
# ----------------------------------
# 1. Download the script:
#
# wget https://raw.githubusercontent.com/Jaydaleywork/TryHackMe/main/scripts/race-condition.py
#
# 2. Run the script:
#
# python3 race-condition.py
#
#
# GITHUB CODESPACES
# -----------------
# If you're inside your TryHackMe repository:
#
# python3 scripts/race-condition.py
#
#
# HOW IT WORKS
# ------------
# 1. Run the script.
# 2. Enter the target endpoint URL.
# 3. Choose the HTTP method.
# 4. Choose how many requests to send.
# 5. Optionally enter headers, cookies or JSON.
# 6. The script sends concurrent requests.
# 7. Review the responses and application state.
#
#
# FINDING REQUEST INFORMATION
# ---------------------------
# 1. Open the target website in your browser.
# 2. Press F12 to open Developer Tools.
# 3. Select the Network tab.
# 4. Perform the action you want to investigate.
# 5. Click the relevant network request.
#
# Headers > General:
# - Request URL
# - Request Method
#
# Headers > Request Headers:
# - Authorization
# - Content-Type
# - Cookie
#
# Payload:
# - JSON or other submitted request data
#
# Not every request needs headers, cookies or JSON.
# Leave optional fields blank when unnecessary.
#
#
# WHAT IS A RACE CONDITION?
# -------------------------
# A race condition occurs when concurrent requests
# interact with the same resource before the
# application finishes updating its state.
#
# This may allow an operation intended to happen
# once to happen multiple times.
#
#
# IMPORTANT
# ---------
# Multiple HTTP 200 responses do not automatically
# confirm a race condition.
#
# Check the application's history or resulting
# state to confirm unintended duplicate actions.
#
# Only test systems you own or have permission
# to assess. Requests may modify application data.
#
# ==========================================

import concurrent.futures
import json
import time
import requests


# ------------------------------------------
# SEND HTTP REQUEST
# ------------------------------------------

def send_request(url, method, headers, cookies, body):

    try:
        response = requests.request(
            method=method,
            url=url,
            headers=headers,
            cookies=cookies,
            json=body,
            timeout=10
        )

        return {
            "status": response.status_code,
            "body": response.text[:300]
        }

    except requests.RequestException as error:

        return {
            "status": "ERROR",
            "body": str(error)
        }


# ------------------------------------------
# TARGET URL
# ------------------------------------------

print("\n==========================================")
print("RACE CONDITION CHECKER")
print("==========================================")

print("\nTARGET URL")
print("Find this in F12 > Network > Headers.")
print("Use the full Request URL.")

url = input("\nEnter target endpoint URL: ").strip()

if not url.startswith(("http://", "https://")):
    raise SystemExit("Invalid URL. Include http:// or https://")


# ------------------------------------------
# HTTP METHOD
# ------------------------------------------

print("\nHTTP METHOD")
print("Find this in F12 > Network > Headers.")
print("Look for Request Method.")
print("Press Enter to use POST.")

method = input(
    "\nHTTP method (GET/POST/PUT/PATCH/DELETE) [POST]: "
).strip().upper() or "POST"

if method not in ("GET", "POST", "PUT", "PATCH", "DELETE"):
    raise SystemExit("Invalid HTTP method.")


# ------------------------------------------
# NUMBER OF REQUESTS
# ------------------------------------------

print("\nNUMBER OF REQUESTS")
print("How many requests should be sent concurrently?")
print("Press Enter to use 10.")

try:
    count = int(
        input("\nNumber of requests [10]: ").strip() or "10"
    )
except ValueError:
    raise SystemExit("Please enter a valid number.")

if not 1 <= count <= 50:
    raise SystemExit("Request count must be between 1 and 50.")


# ------------------------------------------
# OPTIONAL HEADERS
# ------------------------------------------

print("\nOPTIONAL HEADERS")
print("Find these in F12 > Network > Headers.")
print("Enter headers as JSON if required.")
print('Example: {"Authorization": "Bearer YOUR_TOKEN"}')
print("Press Enter to skip.")

headers_input = input("\nHeaders (JSON): ").strip()

try:
    headers = json.loads(headers_input) if headers_input else {}
except json.JSONDecodeError:
    raise SystemExit("Invalid headers JSON.")

if not isinstance(headers, dict):
    raise SystemExit("Headers must be a JSON object.")

if not all(
    isinstance(key, str) and isinstance(value, str)
    for key, value in headers.items()
):
    raise SystemExit("Header names and values must be strings.")


# ------------------------------------------
# OPTIONAL COOKIES
# ------------------------------------------

print("\nOPTIONAL COOKIES")
print("Find these in F12 > Network > Headers.")
print("Look for the Cookie request header.")
print("Example: session=abc123; theme=dark")
print("Press Enter to skip.")

cookie_input = input("\nCookies: ").strip()

cookies = {}

if cookie_input:
    for item in cookie_input.split(";"):
        if "=" not in item:
            raise SystemExit("Invalid cookie format.")

        name, value = item.strip().split("=", 1)
        if not name:
            raise SystemExit("Cookie name cannot be empty.")

        cookies[name] = value


# ------------------------------------------
# OPTIONAL JSON BODY
# ------------------------------------------

print("\nOPTIONAL REQUEST BODY")
print("Find this in F12 > Network > Payload.")
print("Enter JSON if the endpoint requires it.")
print('Example: {"report_id": 12}')
print("Press Enter to skip.")

body_input = input("\nJSON body: ").strip()

try:
    body = json.loads(body_input) if body_input else None
except json.JSONDecodeError:
    raise SystemExit("Invalid JSON body.")


# ------------------------------------------
# DISPLAY CONFIGURATION
# ------------------------------------------

print("\n==========================================")
print("TEST CONFIGURATION")
print("==========================================")

print(f"Target:   {url}")
print(f"Method:   {method}")
print(f"Requests: {count}")

print(f"Headers provided: {'Yes' if headers else 'No'}")
print(f"Cookies provided: {'Yes' if cookies else 'No'}")
print(f"JSON body provided: {'Yes' if body_input else 'No'}")

print("==========================================")


# ------------------------------------------
# SEND CONCURRENT REQUESTS
# ------------------------------------------

confirm = input(
    "\nSend these requests? (yes/no): "
).strip().lower()

if confirm != "yes":
    raise SystemExit("Test cancelled.")

print("\nSending concurrent requests...\n")

start = time.perf_counter()

with concurrent.futures.ThreadPoolExecutor(
    max_workers=count
) as executor:

    futures = [
        executor.submit(
            send_request,
            url,
            method,
            headers,
            cookies,
            body
        )
        for _ in range(count)
    ]

    for index, future in enumerate(
        concurrent.futures.as_completed(futures),
        start=1
    ):

        result = future.result()

        print(f"Request {index}")
        print(f"HTTP Status: {result['status']}")
        print(f"Response: {result['body']}")
        print("-" * 40)


# ------------------------------------------
# TEST SUMMARY
# ------------------------------------------

elapsed = time.perf_counter() - start

print("\n==========================================")
print("TEST COMPLETE")
print("==========================================")

print(f"Completed in {elapsed:.2f} seconds.")
print(f"Requests attempted: {count}")

print(
    "\nCheck the application's history or state "
    "for duplicate operations."
)
