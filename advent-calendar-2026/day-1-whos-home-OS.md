# Day 1 - Who's Home - User Accounts, Operating Systems, Groups, Permissions
**Link:** https://tryhackme.com/room/useraccounts-aoc2026-cynuneio91
**Difficulty:** Easy | **Date:** 2026-12-02 | **Tags:** web, privesc
**Cheat sheet:** [Windows Event Viewer event IDs](../cheatsheets/event-viewer-event-ids.md)

## Summary
McSkidy stops and takes a deep breath. She has managed to regain access to her SOC (Security Operations Centre), but it seems her worries were true... she's HOME ALONE! With everyone gone, she would expect the cyberspace across Wareville to be silent, but that's not quite the case. From her SOC she has detected signs that she's not quite alone here. This could mean either one of her townspeople also did not fall for the suspicious holiday offer, or... we have an unwanted guest in Wareville. One that means the town harm, and McSkidy is the only one able to stand in their way. Time to get your detective hat on, or a Santa hat if you wish; it is Christmas after all. Whatever you're sporting on your head, it's time to put it to use and figure out who's active by assessing User Accounts. However, before we discuss user accounts we must first understand operating systems.

## Learning Objectives
By the end of this room, you will be able to:

Understand what an operating system does and why it keeps track of user accounts.
Tell the difference between standard user and administrator accounts, and explain how groups and built-in accounts fit in.
Use Local Users and Groups and Event Viewer to review accounts, account creations and logins.
Spot a suspicious account and disable it.

## Operating Systems
In our prologue we helped identify which hardware is good for what task. Well, hardware can't do much on its own; something needs to tell it what to do. That's the job of the operating system (OS), the software that sits between you and the hardware. Every time you open an app or save a file, you're asking the OS, and the OS makes it happen.

Common operating systems you may be familiar with include Windows, macOS and Linux (very important in the world of cyber security; stick with your AoC journey to learn more!). McSkidy's workstation runs on an OS called ElfOS, exclusively available in Wareville, but it's closest to Windows, so our examples will be from Windows.

The OS keeps a list of everyone allowed to use the machine, checks who you are when you log in and controls what you can access. Each person on that list has a user account, and if someone is on the Wareville Workstation who shouldn't be, their account is where we'll find them.

## Notes
FLAG THM{b3tt1_d4ngs_l0ck3d_0ut}  -  thanks Steve the Snowman

Administrators - Administrator, betti_user, McSkiddy_Admin, vihari

New accounts - Buzz, created by vihari 30/11/2026 10:05:22, betti_user, created by Adminstrator 29/11/2026 23:47:36, holly, created by vihari 11:20:14

Notice Board
- Buzz = new intern
- Backups run every night at 2pm
- Administrator account for emergencies only, no one should use it. Betti suspcious
- Holly off until 2nd Jan

Mails
- Vihari expected to login remotely
- Holly OOO
- 30/11/2026, 07:58 phishing email

30/11/2026 22:15:31 - Vihari remotely logs in

01/12/2026 02:00:03 - Service account backup svc_backup

01/12/2026 03:12:47 - Remote login from betti_user


## Lessons Learned
lusrmgr.msc - program to see all users and groups

Event viewer - diary
- Windows logs -> Security
- Filter current log
- User account creation = event ID 4720
- Someone logs in = event ID 4626

## Linked Sources
Cheatsheet [Event Viewer ID's](../cheatsheets/event-viewer-event-ids.md)
