#!/usr/bin/env python3

# ==========================================
# ROBOTS.TXT CHECKER - HOW TO USE
# ==========================================
#
# REQUIREMENT: Python 3 must be installed.
#
# WINDOWS (PowerShell)
# --------------------
# 1. Download the script:
#
# Invoke-WebRequest https://raw.githubusercontent.com/Jaydaleywork/TryHackMe/main/scripts/robotstxt-check.py -OutFile robotstxt-check.py
#
# 2. Run the script:
#
# python robotstxt-check.py
#
#
# LINUX / KALI / TRYHACKME ATTACKBOX
# ----------------------------------
# 1. Download the script:
#
# wget https://raw.githubusercontent.com/Jaydaleywork/TryHackMe/main/scripts/robotstxt-check.py
#
# 2. Run the script:
#
# python3 robotstxt-check.py
#
#
# GITHUB CODESPACES
# -----------------
# If you're already inside your TryHackMe repository:
#
# python3 scripts/robotstxt-check.py
#
#
# HOW IT WORKS
# ------------
# 1. Run the script.
# 2. Enter the target URL when prompted.
# 3. The script downloads robots.txt.
# 4. It checks the listed Disallow paths.
# 5. Results appear in the terminal.
#
# Example target: http://10.114.165.52
#
# Only check websites you have permission to test.
#
# ==========================================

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
