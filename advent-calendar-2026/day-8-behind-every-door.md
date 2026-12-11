# Day 8 - Behind Every Door
**Link:** https://tryhackme.com/room/directorybruteforcing-aoc2026-x8fj2k4rqp
**Difficulty:** Easy | **Date:** 2026-12-11 | **Tags:** web, privesc

## Summary
McSkidy has been watching the GET Bandits' pattern for a few days now. Every target so far has had one thing in common: a website. Echo and Techo don't kick down doors; they click around websites until they find the one door nobody remembered to lock.

Their next target looks like it's The Wareville Gazette, the town's local newspaper site. Before the bandits get there first, McSkidy wants to check the Gazette's website herself and see what's hiding behind the homepage.

She's brought you into her SOC hall to help. Today, you're learning the trick the bandits use to find pages that were never supposed to be found.

You don't need any previous experience for this room. If you've never opened a terminal (a text window for typing commands) before, that's completely fine; every command you'll type is explained before you type it, and exactly why you're typing it.

## Learning Objectives
By the end of today, you'll be able to:

Explain what a "hidden" web page or folder actually is
Understand what directory brute-forcing means
Use a real brute-forcing tool to discover hidden pages on a website
Find an exposed configuration file and use it to log into an admin panel


## Notes
Websites have all different pages, nicely labelled to click on and visit, however not all accessible pages are labelled. Admin login page, folder of backup files, settings files... accessible if you visit the site directly.

Directory brute forcing is a tool used to automatically try thousands of common names in seconds, telling you which ones exist.

Lists of common names are a form of dictionary attacks.

Pure brute-force can also work, but will try every single combination in a systematic order, could take hours, or days.

Gobuster is a directory brute-force tool.

Pure brute-force is used where dictionary doesn't work.


Opened up The Wareville Gazette site.

Gobuster requires a target site and a wordlist. A wordlist is a text file with one folder or file name guess per line, like admin, login, backup, config

Opened terminal, pasted gobuster dir -u http://10.114.173.66 -w /usr/share/wordlists/dirb/common.txt

gobuster dir - search for hidden folders and files
-u http://10.114.173.66 - here's the website to check
-w /usr/share/wordlists/dirb/common.txt - here's the list of names to try

Results::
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




## Lessons Learned
