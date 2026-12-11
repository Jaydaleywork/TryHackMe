# Useful Windows Security Event IDs

**Advent room:** [Day 1 - Who's Home](../advent-calendar-2026/day-1-whos-home-OS.md)

In Event Viewer, find these records under **Windows Logs > Security**. The account and time fields help you establish who performed an action and when.

| Event ID | Meaning |
| --- | --- |
| `4624` | A user successfully signed in. |
| `4625` | A sign-in attempt failed. |
| `4634` | A logon session ended. |
| `4720` | A user account was created. |
| `4722` | A user account was enabled. |
| `4726` | A user account was deleted. |
| `4740` | A user account was locked out. |

Use the event details to check the account name, logon type, source information and timestamp. Event IDs are clues for investigation; review the surrounding events and system context before drawing conclusions.

**Note:** An earlier version of this cheat sheet listed `4626` as a sign-in event. The correct event ID for a successful sign-in is `4624`; `4626` is not the standard successful logon event.
