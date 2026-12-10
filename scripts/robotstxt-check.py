#!/usr/bin/env python3

# ROBOTS.TXT CHECKER
#
# Requirements:
#   Python 3 (standard library only)
#
# Linux / Kali / TryHackMe AttackBox:
#
#   wget https://raw.githubusercontent.com/Jaydaleywork/TryHackMe/main/scripts/robotstxt-check.py
#   python3 robotstxt-check.py
#
# Windows PowerShell:
#
#   Invoke-WebRequest -Uri "https://raw.githubusercontent.com/Jaydaleywork/TryHackMe/main/scripts/robotstxt-check.py" -OutFile "robotstxt-check.py"
#   python robotstxt-check.py
#
# GitHub Codespaces:
#
#   python3 scripts/robotstxt-check.py
#
# Usage:
#   Enter the target URL when prompted.
#
# Example:
#   http://10.114.165.52
#
# Only test systems you own or are authorised to assess.
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError
from urllib.parse import urljoin

base = input("Enter target URL (e.g. http://10.114.165.52): ").strip().rstrip("/")

# Download robots.txt
try:
    with urlopen(base + "/robots.txt", timeout=10) as response:
        robots = response.read().decode("utf-8", errors="replace")

except (URLError, TimeoutError) as error:
    raise SystemExit(f"Could not fetch robots.txt: {error}")

# Extract Disallow paths
paths = [
    line.split(":", 1)[1].strip()
    for line in robots.splitlines()
    if line.strip().lower().startswith("disallow:")
    and line.split(":", 1)[1].strip()
]

if not paths:
    print("No Disallow paths found.")
    raise SystemExit

print(f"\nFound {len(paths)} Disallow path(s).\n")

# Check each discovered URL
for path in paths:
    url = urljoin(base + "/", path)

    request = Request(url, method="HEAD")

    try:
        with urlopen(request, timeout=10) as response:
            print(response.status, url)

    except HTTPError as error:
        if error.code in (405, 501):
            try:
                with urlopen(url, timeout=10) as response:
                    print(response.status, url, "(GET fallback)")

            except HTTPError as get_error:
                print(get_error.code, url, "(GET fallback)")

            except (URLError, TimeoutError) as get_error:
                print("unreachable", url, get_error)

        else:
            print(error.code, url)

    except (URLError, TimeoutError) as error:
        print("unreachable", url, error)
