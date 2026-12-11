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

## Script: Read `robots.txt`

The repository includes [`robotstxt-check.py`](../scripts/robotstxt-check.py), which fetches `robots.txt` and lists non-empty `Disallow` directives. It does not request the listed paths. Run it only for a website you own or are authorised to assess.

```console
python3 scripts/robotstxt-check.py
```

### What the script does

**Download `robots.txt`**  
Requests the public crawler-instructions file from the entered base URL.

**Extract `Disallow` paths**  
Collects non-empty `Disallow:` entries from the file.

**Review the listed paths**
The script prints the directives for review. A `Disallow` entry is not an access-control rule and does not grant permission to visit that path.

**Limitations**  
This is a basic learning script, not a full `robots.txt` parser. It does not interpret user-agent groups, wildcard rules or crawl-delay instructions. Some listed paths may be inaccessible, and HTTP status codes do not establish whether access is authorised.
