# Day 10: Let Myself In — SQL Injection

**Room:** [TryHackMe: SQL Injection](https://tryhackme.com/room/sqli-aoc2026-doaxahxvpp) | **Difficulty:** Easy | **Date:** 11 December 2026 | **Tags:** web, SQL

## Summary
It started with an email. A too-good-to-be-true holiday giveaway (a fully paid December off, courtesy of the boss) landed in every inbox in Wareville at once. The whole town packed their bags and left. Every last resident, except McSkidy.

Now she's holding the fort alone from her SOC hall, the nerve centre where every one of the town's systems reports in. She's spent weeks tracking the crew behind the breaches and alerts across Wareville, and by now she knows them by name: the GET Bandits, the web application hackers. Their tricks, their timing, their taste in targets, she's logged all of it.

Which is why the alert now flashing on her board makes her sit forward. The Bandits' signature has surfaced again, this time against the Bank of Wareville Admin Portal: the same move they always open with, an authentication bypass that passes straight through the login page without a valid password. And they didn't just knock and leave. They got in, and they left a stash of their own files sitting on the dashboard behind that login.

McSkidy grins. If the Bandits' files are there for the taking, she's going in after them the exact same way they did. No key. No password. Time to sneak past the front door.

## Learning Objectives

- Explain what an authentication bypass is and why login pages need robust protections.
- Describe SQL injection and its potential impact.
- Explain how parameterised queries prevent untrusted input from changing SQL syntax.


## Notes

The room demonstrated why login forms must treat submitted values as data rather than executable query syntax. SQL injection occurs when untrusted input changes the meaning of a database query.

Other authentication risks include weak default credentials, missing authorisation checks and insecure session handling. Address each with appropriate server-side controls.

**Flag:** `THM{SN34K3D_P45T_TH3_FR0NT_D00R}`


## Lessons Learned

Never build a query by concatenating untrusted input. Use parameterised queries so that user-supplied values remain data.

**Unsafe pattern:**

```python
query = "SELECT * FROM users WHERE username = '" + username + "' AND password = '" + password + "'"
cursor.execute(query)
```

**Safer pattern:**

```python
query = "SELECT * FROM users WHERE username = %s AND password = %s"
cursor.execute(query, (username, password))
```