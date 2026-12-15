# Day 10 - Let Myself In
**Link:** https://tryhackme.com/room/sqli-aoc2026-doaxahxvpp
**Difficulty:** Easy | **Date:** 2026-12-11 | **Tags:** web, privesc
**Cheat sheet:** [SQL injection](../cheatsheets/SQL-injection.md)

## Summary
It started with an email. A too-good-to-be-true holiday giveaway (a fully paid December off, courtesy of the boss) landed in every inbox in Wareville at once. The whole town packed their bags and left. Every last resident, except McSkidy.

Now she's holding the fort alone from her SOC hall, the nerve centre where every one of the town's systems reports in. She's spent weeks tracking the crew behind the breaches and alerts across Wareville, and by now she knows them by name: the GET Bandits, the web application hackers. Their tricks, their timing, their taste in targets, she's logged all of it.

Which is why the alert now flashing on her board makes her sit forward. The Bandits' signature has surfaced again, this time against the Bank of Wareville Admin Portal: the same move they always open with, an authentication bypass that passes straight through the login page without a valid password. And they didn't just knock and leave. They got in, and they left a stash of their own files sitting on the dashboard behind that login.

McSkidy grins. If the Bandits' files are there for the taking, she's going in after them the exact same way they did. No key. No password. Time to sneak past the front door.

## Learning Objectives
Understand what an authentication bypass is and why login pages are prime targets
Understand what SQL injection is and why it's dangerous
Bypass a login using a basic SQL injection payload
Understand how parameterised queries prevent SQL injection


## Notes
Opened up Bank of Wareville admin portal, provided to me by TryHackMe.
How to bypass admin portal?

Pasted:
There are many ways to open that door. A few of the classics:

Default or weak credentials: leftover accounts like admin / admin that nobody ever got around to changing.

Logic flaws: browsing straight to a page that forgets to check whether you logged in, or tampering with a value like isAdmin=false on its way to the server.

Session and token tricks: guessing, replaying, or forging the cookie or token the app uses to remember who you are.

SQL injection: feeding the login form input that rewrites the database query behind it, so the query approves you anyway. This is our focus today.


Entered `' ' OR 1=1 --`

Successfulyl enterred the portal

Flag obtained `THM{SN34K3D_P45T_TH3_FR0NT_D00R}`


## Lessons Learned

`' OR 1=1 --`
Above command closes off the username query, OR 1=1 makes the whole statement true, -- comments out the remaining query, preventing need for a password

Vulnerable
```
query = "SELECT * FROM users WHERE username = '" + username + "' AND password = '" + password + "'"
cursor.execute(query)
```

Secure
```
query = "SELECT * FROM users WHERE username = %s AND password = %s"
cursor.execute(query, (username, password))
```

## Linked Sources
Cheatsheet - [What is SQL Injection](../cheatsheets/SQL-injection.md)
