OSINT stands for Open Source Intelligence. "Open source" here has nothing to do with software; it just means the information is out in the open and free for anyone to access. Reading someone's public profile is OSINT. Looking up a company's staff page is OSINT. No hacking, no passwords, no laws broken. That is exactly what makes it so useful to attackers, and so hard to spot: the target never even knows you were looking.

Most websites have a file called robots.txt sitting at the root of the site. It is a polite note to search engines like Google, listing the pages the site owner would rather not have appear in search results. Two things to know about it. First, it is public, and you can read it just by visiting it. Second, "please don't index this" is not the same as "you can't go here". It is a note asking search engines to look away, and nothing more.

very file quietly records information about itself, called metadata. A photo remembers the camera that took it, the date, and sometimes the exact GPS location. A document remembers the program that made it and, very often, the account name of the person who wrote it. None of this shows on screen when you open the file. It is written automatically, and almost nobody publishing a file knows it is in there.

Hardly anyone invents a fresh username for every website they join. People pick a handle they like and reuse it for years, across social media, forums, gaming accounts, and work systems. So one username found in one place becomes a thread you can pull. Search for it everywhere and you start collecting the same person's accounts, one after another. There are tools that automate this, such as Sherlock and WhatsMyName, which check a single name against hundreds of sites at once.

Automated username search tools
- Sherlock
- WhatsMyName

Exiftool used to read MetaData

Automation tool for scraping robots.txt

import requests
from urllib.parse import urljoin

target = "URL"

# Download robots.txt
response = requests.get(f"{target}/robots.txt", timeout=10)
response.raise_for_status()

print("[+] Checking robots.txt\n")

# Extract Disallow entries
for line in response.text.splitlines():
    line = line.strip()

    if line.lower().startswith("disallow:"):
        path = line.split(":", 1)[1].strip()

        if not path:
            continue

        url = urljoin(target, path)

        try:
            result = requests.get(url, timeout=10)

            print(f"[{result.status_code}] {url}")

            if result.status_code == 200:
                print("    [+] Page accessible!")

        except requests.RequestException as error:
            print(f"[-] Error: {error}")
