OSINT stands for Open Source Intelligence. "Open source" here has nothing to do with software; it just means the information is out in the open and free for anyone to access. Reading someone's public profile is OSINT. Looking up a company's staff page is OSINT. No hacking, no passwords, no laws broken. That is exactly what makes it so useful to attackers, and so hard to spot: the target never even knows you were looking.

Most websites have a file called robots.txt sitting at the root of the site. It is a polite note to search engines like Google, listing the pages the site owner would rather not have appear in search results. Two things to know about it. First, it is public, and you can read it just by visiting it. Second, "please don't index this" is not the same as "you can't go here". It is a note asking search engines to look away, and nothing more.

very file quietly records information about itself, called metadata. A photo remembers the camera that took it, the date, and sometimes the exact GPS location. A document remembers the program that made it and, very often, the account name of the person who wrote it. None of this shows on screen when you open the file. It is written automatically, and almost nobody publishing a file knows it is in there.

Hardly anyone invents a fresh username for every website they join. People pick a handle they like and reuse it for years, across social media, forums, gaming accounts, and work systems. So one username found in one place becomes a thread you can pull. Search for it everywhere and you start collecting the same person's accounts, one after another. There are tools that automate this, such as Sherlock and WhatsMyName, which check a single name against hundreds of sites at once.

Automated username search tools
- Sherlock
- WhatsMyName

Exiftool used to read MetaData

## Automation tool for scraping robots.txt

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

*## Extract Disallow paths*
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
