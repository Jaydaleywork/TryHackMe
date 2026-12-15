# Day 5 - Open House - OSINT
**Link:** https://tryhackme.com/room/osint-aoc2026-ux3m6ejgdy
**Difficulty:** Easy | **Date:** 2026-12-10 | **Tags:** web, privesc
**Cheat sheet:** [OSINT](../cheatsheets/OSINT.md)

## Summary
Something about that phishing email has been bothering McSkidy all morning. It wasn't a generic scam. Every single person in Wareville got one, and every single one was different. The baker's mentioned her bakery by name. The harbourmaster's knew which boat he owned. The whole town clicked because every email read like it had been written by someone who actually knew them.

Nobody broke into anything to learn all that, and McSkidy is fairly sure the bandits never had to. She thinks the town simply handed it over, one page and one post at a time, and nobody noticed. There is one way to find out, so she opens a browser and starts looking at Wareville the way an attacker would.

## Learning Objectives
Understand what OSINT is and why attackers start there
Find pages a website did not intend you to visit
Read the hidden details stored inside a file
Follow a username to the person behind it


## Notes
Opened Firefox, visited http://10.114.165.52 That is the public website for the Wareville Gazette newspaper.
'Our Team' section on the site lists all members of the team and their e-mail address
Our Team

The Gazette is produced by a small newsroom. If you have a story, contact the relevant desk directly.
| Name	| Role	| Email | 
|---|---|---|
|Marguerite Holloway	| Editor	| marguerite.holloway@gazette.thm|
|Jamie Frostwood	| Features Editor	| jamie.frostwood@gazette.thm|
|Priya Danniston	| Harbour Correspondent	| priya.danniston@gazette.thm|
|Ade Marchetti	| Business Desk	| ade.marchetti@gazette.thm|
|Tomas Bell	| Photography	| tomas.bell@gazette.thm|
|Nell Okonkwo	| Subscriptions	| nell.okonkwo@gazette.thm|

We also know the e-mail formatting, so it's easy to target anyone with firstname.lastname@business.thm

Visiting `http://10.114.165.52/robots.txt`

Contents:
```
User-agent: *
Allow: /
Disallow: /archive/
```

Visiting `http://10.114.165.52/archive/`

Contents:

Contributor Archive

Internal reference for the newsdesk. Byline handles are used in the copy system and on filed documents. Not linked from the public site.

mholloway

Marguerite Holloway has edited the Gazette since 2011. She joined from the regional desk and lives on the harbour road.

jfrostwood

Jamie Frostwood has written for the Gazette since 2019 and took over the features desk in 2023. Covers the town council, the harbour redevelopment, and the winter markets. Keen sea swimmer, reluctant cyclist.

pdanniston

Priya Danniston reports on the harbour and the fishing fleet. Joined the Gazette in 2022.

amarchetti

Ade Marchetti covers business and the local economy, and compiles the annual circulation figures.
Filed documents

Board papers and circulation reports are filed here for reference.
Annual Report 2025 (PDF)


Saving PDF to machine.

Running `exiftool` inside cmd

Metadate includes:
```
root@ip-10-114-187-90:~# exiftool Downloads/WarevilleGazetteAnnualReport2025.pdf
ExifTool Version Number         : 12.76
File Name                       : WarevilleGazetteAnnualReport2025.pdf
Directory                       : Downloads
File Size                       : 2.4 kB
File Modification Date/Time     : 2026:12:10 07:33:39+00:00
File Access Date/Time           : 2026:12:10 07:33:39+00:00
File Inode Change Date/Time     : 2026:12:10 07:33:39+00:00
File Permissions                : -rw-r--r--
File Type                       : PDF
File Type Extension             : pdf
MIME Type                       : application/pdf
PDF Version                     : 1.3
Linearized                      : No
Author                          : jfrostwood
Create Date                     : 2025:11:14 09:42:17+00:00
Creator                         : Microsoft Word
Modify Date                     : 2025:11:14 09:42:17+00:00
Producer                        : Microsoft Word
Subject                         : Circulation and readership review
Title                           : The Wareville Gazette - Annual Report 2025
Trapped                         : False
Page Mode                       : UseNone
Page Count                      : 1

```

Username = jfrostwood, appears to link to Jamie Frostwood	Features Editor	jamie.frostwood@gazette.thm from the earlier publish.

From the archive site:
jfrostwood

Jamie Frostwood has written for the Gazette since 2019 and took over the features desk in 2023. Covers the town council, the harbour redevelopment, and the winter markets. Keen sea swimmer, reluctant cyclist.

## Debrief
Running `exiftool` on the downloaded report surfaced embedded document metadata that identifies a staff member, a reusable username.

Document metadata routinely leaks author identities usable for attribution and pretext building.

Flow:
- Download report to local directory
- Run `exiftool` on the file
- Read Author metadata field



Fetching robots.txt and then loading the archive path shows a non-linked page was reached through public discovery.

---

Crawler directives disclose paths the owner did not intend to surface, a common OSINT entry point.

Flow:
- Fetch robots.txt
- Load disallowed archive path

---

Robots.txt was fetched, but no disallowed path request appears in the log before the archive visits. Confirm each Disallow entry is explicitly loaded.

Flow:
- Open robots.txt
- Note Disallow path
- Append path to base URL and load

- Not entirely sure what this means, I did note the disallow path and visited it.

- Automate robots.txt Disallow path testing
  Use a quick script to enumerate and status-check each Disallow entry from robots.txt.
  
## Lessons Learned

Theory: OSINT stands for Open Source Intelligence. "Open source" here has nothing to do with software; it just means the information is out in the open and free for anyone to access. Reading someone's public profile is OSINT. Looking up a company's staff page is OSINT. No hacking, no passwords, no laws broken. That is exactly what makes it so useful to attackers, and so hard to spot: the target never even knows you were looking.

---

Theory: Most websites have a file called robots.txt sitting at the root of the site. It is a polite note to search engines like Google, listing the pages the site owner would rather not have appear in search results. Two things to know about it. First, it is public, and you can read it just by visiting it. Second, "please don't index this" is not the same as "you can't go here". It is a note asking search engines to look away, and nothing more.

---

Theory: Every file quietly records information about itself, called metadata. A photo remembers the camera that took it, the date, and sometimes the exact GPS location. A document remembers the program that made it and, very often, the account name of the person who wrote it. None of this shows on screen when you open the file. It is written automatically, and almost nobody publishing a file knows it is in there.

---

Theory: Hardly anyone invents a fresh username for every website they join. People pick a handle they like and reuse it for years, across social media, forums, gaming accounts, and work systems. So one username found in one place becomes a thread you can pull. Search for it everywhere and you start collecting the same person's accounts, one after another. There are tools that automate this, such as Sherlock and WhatsMyName, which check a single name against hundreds of sites at once.

---

Automate robots.txt Disallow path testing
Use a quick script to enumerate and status-check each Disallow entry from robots.txt.

### Script to enumerate and status-check each Disallow entry from robots.txt

- Asked Copilot about the automation and how to do it, here is the result:
- It provided a Python script:

```
import requests
from urllib.parse import urljoin

target = "http://10.114.165.52"

*## Download robots.txt*
response = requests.get(f"{target}/robots.txt", timeout=10)
response.raise_for_status()

print("[+] Checking robots.txt\n")

*## Extract Disallow entries*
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


## TryHackMe's AI script version:

from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError

base = input("Gazette base URL (for example, http://<target-IP>): ").rstrip("/")

try:
    with urlopen(base + "/robots.txt", timeout=10) as response:
        robots = response.read().decode("utf-8", errors="replace")
except (URLError, TimeoutError) as error:
    raise SystemExit(f"Could not fetch robots.txt: {error}")

paths = [
    line.split(":", 1)[1].strip()
    for line in robots.splitlines()
    if line.strip().lower().startswith("disallow:")
    and line.split(":", 1)[1].strip()
]

for path in paths:
    url = base + (path if path.startswith("/") else "/" + path)
    request = Request(url, method="HEAD")
    try:
        with urlopen(request, timeout=10) as response:
            print(response.status, url)
    except HTTPError as error:
        print(error.code, url)
    except (URLError, TimeoutError) as error:
        print("unreachable", url, error)

```
### Some websites don't support HEAD requests.

For example:

200 = The requested resource is accessible.
403 = Access forbidden.
404 = Resource not found.
405 = The server doesn't support that request method.
A 405 doesn't necessarily mean the page is inaccessible.


### Fallback script, which resorts to GET if HEAD requests aren't supported:
```
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError
from urllib.parse import urljoin

base = input("Enter target URL (e.g. http://10.114.165.52): ").rstrip("/")

*## Download robots.txt*
try:
    with urlopen(base + "/robots.txt", timeout=10) as response:
        robots = response.read().decode("utf-8", errors="replace")

except (URLError, TimeoutError) as error:
    raise SystemExit(f"Could not fetch robots.txt: {error}")

**##Extract Disallow paths*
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

*## Check each discovered URL*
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
```

## Linked Sources
Cheatsheet - [OSINT](../cheatsheets/OSINT.md)

Robots.txt checker script [robotstxt-check.py](../scripts/robotstxt-check.py)
