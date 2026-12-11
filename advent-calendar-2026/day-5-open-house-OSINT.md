# Day 5: Open House — OSINT

**Room:** [TryHackMe: OSINT](https://tryhackme.com/room/osint-aoc2026-ux3m6ejgdy) | **Difficulty:** Easy | **Date:** 10 December 2026 | **Tags:** OSINT, metadata

## Summary
Something about that phishing email has been bothering McSkidy all morning. It wasn't a generic scam. Every single person in Wareville got one, and every single one was different. The baker's mentioned her bakery by name. The harbourmaster's knew which boat he owned. The whole town clicked because every email read like it had been written by someone who actually knew them.

Nobody broke into anything to learn all that, and McSkidy is fairly sure the bandits never had to. She thinks the town simply handed it over, one page and one post at a time, and nobody noticed. There is one way to find out, so she opens a browser and starts looking at Wareville the way an attacker would.

## Learning Objectives

- Explain what OSINT is and why it is used.
- Recognise that public web content and crawler directives may reveal information.
- Inspect metadata in a file.
- Understand the privacy risks of reusing usernames.


## Notes
### Public website

Opened Firefox and visited the Wareville Gazette website in the authorised TryHackMe room. Its **Our Team** section listed staff members and their email addresses.

The Gazette is produced by a small newsroom. If you have a story, contact the relevant desk directly.

| Name | Role | Email |
| --- | --- | --- |
| Marguerite Holloway | Editor | `marguerite.holloway@gazette.thm` |
| Jamie Frostwood | Features Editor | `jamie.frostwood@gazette.thm` |
| Priya Danniston | Harbour Correspondent | `priya.danniston@gazette.thm` |
| Ade Marchetti | Business Desk | `ade.marchetti@gazette.thm` |
| Tomas Bell | Photography | `tomas.bell@gazette.thm` |
| Nell Okonkwo | Subscriptions | `nell.okonkwo@gazette.thm` |

The email format also illustrates how a predictable address pattern can expose personal information. Do not assume that a matching address proves an identity.

### `robots.txt`

In the authorised room, `robots.txt` contained the following directives:

```text
User-agent: *
Allow: /
Disallow: /archive/
```

Crawler directives are public hints, not access controls or permission to access a path.

### Archive and document metadata

**Archive page:**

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
**Filed documents**

Board papers and circulation reports are filed here for reference.
Annual Report 2025 (PDF)


Downloaded the PDF to the lab machine.

### Inspecting the PDF metadata

Metadata includes:

```text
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

The `Author` field contains the username `jfrostwood`.

This matches Jamie Frostwood, Features Editor, listed earlier in the room.

**Archive profile:** `jfrostwood`

Jamie Frostwood has written for the Gazette since 2019 and took over the features desk in 2023. Covers the town council, the harbour redevelopment, and the winter markets. Keen sea swimmer, reluctant cyclist.

## Debrief

- **Metadata:** `exiftool` showed that a report's author field contained a staff username. File metadata can reveal personal information and should be reviewed before publication.
- **Crawler directives:** `robots.txt` disclosed a path in the authorised lab. Such directives are public and are not an access-control mechanism.
- **Attribution:** A username found in one public source may match a staff profile, but a matching handle alone does not establish identity.
  
## Lessons Learned

- **Open-source intelligence:** OSINT is information gathered from publicly available sources. Public availability does not remove privacy, legal or terms-of-service obligations.
- **Crawler directives:** `robots.txt` gives crawlers guidance. It does not protect a path or grant permission to access it.
- **Metadata:** Images and documents may contain details such as timestamps, software names, authors or location data. Review metadata before publishing files.
- **Username reuse:** Reused usernames can create links between accounts, but a matching username is not proof that the accounts belong to the same person.

### Script reference

The repository's [`robotstxt-check.py`](../scripts/robotstxt-check.py) fetches `robots.txt` and lists its non-empty `Disallow` directives. It does not request the listed paths. Use it only with a website you own or are authorised to assess.

```console
python3 scripts/robotstxt-check.py
```
