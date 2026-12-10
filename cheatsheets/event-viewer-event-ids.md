# OSINT (Open Source Intelligence)

OSINT stands for **Open Source Intelligence**. Here, "open source" means information that is publicly available, not open-source software. Reading a public profile or a company's staff page are examples of OSINT. Gathering public information generally does not require hacking or passwords, although privacy rules, website terms and applicable laws still matter.

This is useful to attackers because publicly available information can reveal details about a target without directly interacting with them.

---

## `robots.txt`

Many websites publish a `robots.txt` file at the root of their site. It gives web crawlers instructions about which paths they should avoid crawling.

**Example:** `https://example.com/robots.txt`

- The file is publicly accessible when published.
- A `Disallow` instruction is **not** an access-control rule.
- It does not guarantee a page will be excluded from search results or prevent people from visiting it.

---

## Metadata

Files may contain information about how they were created, known as **metadata**.

**Examples:**

- Photos may contain camera details, timestamps and sometimes GPS coordinates.
- Documents may contain application details and author or account information.
- Some metadata is not visible when viewing the file normally.

**Tool:** `exiftool` can inspect metadata in supported files.

---

## Username Reuse

People often reuse the same username across different websites, such as social networks, forums and gaming services. Searching for a public username can help identify other accounts that use the same handle. A matching username alone does not prove that the accounts belong to the same person.

### Automated username search tools

- **Sherlock:** Checks whether a username appears on supported sites.
- **WhatsMyName:** Helps search for usernames across many services.

---

## Python: Check Paths Listed in `robots.txt`

This example prompts for a base URL, downloads its `robots.txt` file, extracts `Disallow` paths and checks their HTTP status codes. It tries a `HEAD` request first and falls back to `GET` if the server responds with `405` or `501`.

**Use only against sites you own or are authorised to test.** A path appearing in `robots.txt` does not grant permission to access it.

```python
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError
from urllib.parse import urljoin

base = input("Enter target URL (e.g. http://10.114.165.52): ").rstrip("/")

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
```

### What the script does

**Download `robots.txt`**  
Requests the public crawler-instructions file from the entered base URL.

**Extract `Disallow` paths**  
Collects non-empty `Disallow:` entries from the file.

**Check each URL**  
Sends a `HEAD` request and prints the HTTP status. If `HEAD` is not supported (`405` or `501`), tries `GET` instead.

**Limitations**  
This is a basic learning script, not a full `robots.txt` parser. It does not interpret user-agent groups, wildcard rules or crawl-delay instructions. Some listed paths may be inaccessible, and HTTP status codes do not establish whether access is authorised.
