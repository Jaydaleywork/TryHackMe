#!/usr/bin/env python3
"""Fetch robots.txt and list its non-empty Disallow directives.

Use this only with a website you own or are authorised to assess. The script
does not request the paths listed in robots.txt.
"""

from urllib.error import URLError
from urllib.parse import urlsplit
from urllib.request import urlopen


base_url = input("Enter an authorised website URL (for example, https://example.com): ")
base_url = base_url.strip().rstrip("/")
parsed_url = urlsplit(base_url)

if parsed_url.scheme not in {"http", "https"} or not parsed_url.netloc:
    raise SystemExit("Enter a valid website URL beginning with http:// or https://.")

try:
    with urlopen(f"{base_url}/robots.txt", timeout=10) as response:
        robots_txt = response.read().decode("utf-8", errors="replace")
except (URLError, TimeoutError) as error:
    raise SystemExit(f"Could not fetch robots.txt: {error}") from error

disallowed_paths = []
for line in robots_txt.splitlines():
    directive, separator, value = line.partition(":")
    if separator and directive.strip().lower() == "disallow" and value.strip():
        disallowed_paths.append(value.strip())

if not disallowed_paths:
    print("No non-empty Disallow paths found.")
else:
    print(f"Found {len(disallowed_paths)} non-empty Disallow path(s):")
    for path in disallowed_paths:
        print(f"- {path}")
