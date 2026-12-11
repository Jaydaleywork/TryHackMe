# Day 1: Who's Home? — User Accounts, Operating Systems, Groups and Permissions

**Room:** [TryHackMe: Who's Home?](https://tryhackme.com/room/useraccounts-aoc2026-cynuneio91) | **Difficulty:** Easy | **Date:** 2 December 2026 | **Tags:** Windows, accounts

## Summary
McSkidy stops and takes a deep breath. She has managed to regain access to her SOC (Security Operations Centre), but it seems her worries were true... she's HOME ALONE! With everyone gone, she would expect the cyberspace across Wareville to be silent, but that's not quite the case. From her SOC she has detected signs that she's not quite alone here. This could mean either one of her townspeople also did not fall for the suspicious holiday offer, or... we have an unwanted guest in Wareville. One that means the town harm, and McSkidy is the only one able to stand in their way. Time to get your detective hat on, or a Santa hat if you wish; it is Christmas after all. Whatever you're sporting on your head, it's time to put it to use and figure out who's active by assessing User Accounts. However, before we discuss user accounts we must first understand operating systems.

## Learning Objectives

By the end of this room, you will be able to:

- Explain what an operating system does and why it keeps track of user accounts.
- Distinguish standard-user accounts from administrator accounts, and describe the role of groups and built-in accounts.
- Use Local Users and Groups and Event Viewer to review accounts, account creation and sign-ins.
- Identify and disable a suspicious account.

## Operating Systems
In our prologue we helped identify which hardware is good for what task. Well, hardware can't do much on its own; something needs to tell it what to do. That's the job of the operating system (OS), the software that sits between you and the hardware. Every time you open an app or save a file, you're asking the OS, and the OS makes it happen.

Common operating systems you may be familiar with include Windows, macOS and Linux (very important in the world of cyber security; stick with your AoC journey to learn more!). McSkidy's workstation runs on an OS called ElfOS, exclusively available in Wareville, but it's closest to Windows, so our examples will be from Windows.

The OS keeps a list of everyone allowed to use the machine, checks who you are when you log in and controls what you can access. Each person on that list has a user account, and if someone is on the Wareville Workstation who shouldn't be, their account is where we'll find them.

## Notes

- **Flag:** `THM{b3tt1_d4ngs_l0ck3d_0ut}` — thanks, Steve the Snowman.
- **Administrators:** Administrator, `betti_user`, `McSkiddy_Admin` and `vihari`.
- **New accounts:**
  - `Buzz` was created by `vihari` on 30 November 2026 at 10:05:22.
  - `betti_user` was created by the Administrator on 29 November 2026 at 23:47:36.
  - `holly` was created by `vihari` at 11:20:14; the date was not recorded in these notes.

### Noticeboard

- Buzz is a new intern.
- Backups run nightly at 02:00.
- The Administrator account is for emergencies and should not be used for routine work.
- Holly is away until 2 January.

### Email and Sign-in Notes

- Vihari was expected to sign in remotely.
- Holly is out of the office.
- A phishing email was received at 07:58 on 30 November 2026.
- Vihari signed in remotely at 22:15:31 on 30 November 2026.
- The `svc_backup` service account ran at 02:00:03 on 1 December 2026.
- `betti_user` signed in remotely at 03:12:47 on 1 December 2026.


## Lessons Learned

- `lusrmgr.msc` opens Local Users and Groups.
- In Event Viewer, use **Windows Logs > Security** and filter the current log.
- Event ID `4720` records a user account being created.
- Event ID `4624` records a successful sign-in.
