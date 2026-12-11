# Day 8: Behind Every Door — Directory Discovery

**Room:** [TryHackMe: Directory Brute-Forcing](https://tryhackme.com/room/directorybruteforcing-aoc2026-x8fj2k4rqp) | **Difficulty:** Easy | **Date:** 11 December 2026 | **Tags:** web, reconnaissance

## Summary
McSkidy has been watching the GET Bandits' pattern for a few days now. Every target so far has had one thing in common: a website. Echo and Techo don't kick down doors; they click around websites until they find the one door nobody remembered to lock.

Their next target looks like it's The Wareville Gazette, the town's local newspaper site. Before the bandits get there first, McSkidy wants to check the Gazette's website herself and see what's hiding behind the homepage.

She's brought you into her SOC hall to help. Today, you're learning the trick the bandits use to find pages that were never supposed to be found.

You don't need any previous experience for this room. If you've never opened a terminal (a text window for typing commands) before, that's completely fine; every command you'll type is explained before you type it, and exactly why you're typing it.

## Learning Objectives

By the end of today, you'll be able to:

- Explain what an unlinked web page or directory is.
- Describe directory discovery and its limitations.
- Recognise the risk of publicly exposed configuration files.
- Explain why credentials must not be stored in public files.


## Notes

The following activity and command output are from the authorised TryHackMe room. Do not run directory-discovery tools against systems without explicit permission.
Websites often link to their main pages, but other accessible paths may not appear in the navigation. Examples include an administration page, a backup directory or a configuration file.

Directory brute-forcing is a technique that checks candidate path names to identify which ones may exist.

Lists of common names are called wordlists.

Brute-force guessing tries every combination in a defined space and can take much longer than using a wordlist.

Gobuster is a directory-discovery tool. Use it only within an explicitly authorised scope.


Opened up The Wareville Gazette site.

Gobuster requires a target site and a wordlist. A wordlist is a text file with one folder or file name guess per line, like admin, login, backup, config

Opened terminal, pasted:

```sh
gobuster dir -u http://10.114.173.66 -w /usr/share/wordlists/dirb/common.txt
```

The command options mean:

```text
gobuster dir - search for hidden folders and files
-u http://10.114.173.66 - here's the website to check
-w /usr/share/wordlists/dirb/common.txt - here's the list of names to try
```

Results:

```text
root@ip-10-114-187-7:~# gobuster dir -u http://10.114.173.66 -w /usr/share/wordlists/dirb/common.txt
===============================================================
Gobuster v3.6
by OJ Reeves (@TheColonial) & Christian Mehlmauer (@firefart)
===============================================================
[+] Url:                     http://10.114.173.66
[+] Method:                  GET
[+] Threads:                 10
[+] Wordlist:                /usr/share/wordlists/dirb/common.txt
[+] Negative Status codes:   404
[+] User Agent:              gobuster/3.6
[+] Timeout:                 10s
===============================================================
Starting gobuster in directory enumeration mode
===============================================================
/.hta                 (Status: 403) [Size: 278]
/.htpasswd            (Status: 403) [Size: 278]
/admin                (Status: 301) [Size: 314] [--> http://10.114.173.66/admin/]
/.htaccess            (Status: 403) [Size: 278]
/index.html           (Status: 200) [Size: 5548]
/server-status        (Status: 403) [Size: 278]
Progress: 4614 / 4615 (99.98%)
===============================================================
Finished
===============================================================
root@ip-10-114-187-7:~#
```

Status code:

- `200` Found it, and it's open; this is a real page you can visit
- `301` Found it, but it redirects somewhere else; still worth a look
- `403` Found it, but it's locked. Interesting, but not somewhere we can get into today

`http://10.114.173.66/admin/` - staff login page

Running the same command instead, this time adding `-x env` at the end. This should search the same list but append `.env` to each name. These small settings files could store database logins or admin passwords.

```sh
gobuster dir -u http://10.114.173.66 -w /usr/share/wordlists/dirb/common.txt -x env
```

```text
root@ip-10-114-187-7:~# gobuster dir -u http://10.114.173.66 -w /usr/share/wordlists/dirb/common.txt -x env
===============================================================
Gobuster v3.6
by OJ Reeves (@TheColonial) & Christian Mehlmauer (@firefart)
===============================================================
[+] Url:                     http://10.114.173.66
[+] Method:                  GET
[+] Threads:                 10
[+] Wordlist:                /usr/share/wordlists/dirb/common.txt
[+] Negative Status codes:   404
[+] User Agent:              gobuster/3.6
[+] Extensions:              env
[+] Timeout:                 10s
===============================================================
Starting gobuster in directory enumeration mode
===============================================================
/.hta.env             (Status: 403) [Size: 278]
/.htaccess.env        (Status: 403) [Size: 278]
/.hta                 (Status: 403) [Size: 278]
/.htpasswd            (Status: 403) [Size: 278]
/.htaccess            (Status: 403) [Size: 278]
/.htpasswd.env        (Status: 403) [Size: 278]
/admin                (Status: 301) [Size: 314] [--> http://10.114.173.66/admin/]
/config.env           (Status: 200) [Size: 76]
/index.html           (Status: 200) [Size: 5548]
/server-status        (Status: 403) [Size: 278]
Progress: 9228 / 9230 (99.98%)
===============================================================
Finished
===============================================================
root@ip-10-114-187-7:~#
```

A new file turns up: `/config.env`, reachable with status 200.

It contains:

```env
APP_NAME=Wareville Gazette CMS
CMS_USERNAME=<redacted>
CMS_PASSWORD=<redacted>
```

Flag captured: `THM{WEBSITE_HACKED001}`

## Debrief
Directory brute-forcing surfaced /admin and an exposed config.env file, and the leaked file was retrieved, exposing credentials that were then used against the admin login.

Exposed configuration files are a common real-world source of credential leakage, and finding them is a core web recon skill.

Flow:
- Run gobuster with common wordlist
- Rerun with env extension to find config.env
- Retrieve config.env and authenticate to /admin

The first enumeration pass used the correct target and wordlist, returning /.hta, /.htaccess, and /admin results that guided the next steps.


Starting with a standard wordlist provides broad coverage quickly and produces actionable paths for follow-up.

Flow:
- Select common wordlist for directory discovery
- Run gobuster against the target
- Review 200, 301, and 403 responses


Improvement:
The homepage was reached at 766s before enumeration began, which is good practice, but the browser check was not followed by any explicit confirmation of the scan baseline.

Flow:
- Verify target reachability in browser
- Record baseline response before scanning



## Lessons Learned

Directory discovery uses candidate path names to identify resources that may be exposed unintentionally. Treat results as leads, not proof of a vulnerability; verify findings only within the authorised scope.

Configuration files should not be publicly accessible if they contain credentials. Store secrets outside the web root, restrict access, and rotate any credentials that may have been exposed.
