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
# If you're already inside your TryHackMe repository:
#
# python3 scripts/race-condition.py
#
#
# HOW IT WORKS
# ------------
# 1. Run the script.
# 2. Enter the full target endpoint URL.
# 3. Choose the HTTP method (GET or POST).
# 4. Enter how many requests to send.
# 5. The script sends requests concurrently.
# 6. Results appear in the terminal.
# 7. Check the application for duplicate actions.
#
# Example target:
# http://10.113.186.217/api/reports/12/issue-token
#
# Example configuration:
# Method: POST
# Requests: 10
#
#
# WHAT IS A RACE CONDITION?
# -------------------------
# A race condition occurs when multiple requests
# interact with the same resource before the
# application finishes updating its state.
#
# This can allow actions intended to happen once
# to happen multiple times.
#
# Examples include:
# - Redeeming a single-use voucher multiple times.
# - Generating duplicate investigation tokens.
# - Processing duplicate transactions.
#
#
# UNDERSTANDING THE RESULTS
# -------------------------
# HTTP 200: Request succeeded.
# HTTP 201: Resource created.
# HTTP 400: Bad request.
# HTTP 401: Authentication required.
# HTTP 403: Access forbidden.
# HTTP 404: Endpoint not found.
# HTTP 405: HTTP method not allowed.
# HTTP 409: Conflict with application state.
# HTTP 429: Too many requests.
# HTTP 500: Internal server error.
#
# IMPORTANT:
# Multiple successful responses do not automatically
# confirm a race condition.
#
# Check the application's database, history or
# resulting state to confirm duplicate operations.
#
# Only test systems you own or have permission
# to assess. Concurrent requests can modify data.
#
# ==========================================

import concurrent.futures
import requests
import time


# Send a single HTTP request
def send_request(url, method, timeout):
    try:
        response = requests.request(
            method=method,
            url=url,
            timeout=timeout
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


# Get target information
url = input(
    "Enter target endpoint URL: "
).strip()

if not url.startswith(("http://", "https://")):
    raise SystemExit(
        "Invalid URL. Include http:// or https://"
    )


# Select HTTP method
method = input(
    "HTTP method (GET/POST) [POST]: "
).strip().upper() or "POST"

if method not in ("GET", "POST"):
    raise SystemExit(
        "Invalid method. Choose GET or POST."
    )


# Select number of requests
try:
    count = int(
        input(
            "Number of concurrent requests [10]: "
        ).strip() or "10"
    )
except ValueError:
    raise SystemExit(
        "Please enter a valid number."
    )

if not 1 <= count <= 50:
    raise SystemExit(
        "Request count must be between 1 and 50."
    )


# Request timeout
timeout = 10


# Display configuration
print("\n==========================================")
print("RACE CONDITION TEST")
print("==========================================")
print(f"Target:   {url}")
print(f"Method:   {method}")
print(f"Requests: {count}")
print("==========================================\n")


# Send concurrent requests
print("Sending concurrent requests...\n")

start = time.perf_counter()

with concurrent.futures.ThreadPoolExecutor(
    max_workers=count
) as executor:

    futures = [
        executor.submit(
            send_request,
            url,
            method,
            timeout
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


# Calculate execution time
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
