# Day 13 - Neighbourhood Watch - SOC Fundamentals
**Link:** - https://tryhackme.com/room/socfundamentals-aoc2026-ta70kvk9k1
**Difficulty:** Easy | **Date:** 2026-12-13 | **Tags:** web, privesc

## Summary
The lights flicker once, twice, then Wareville disappears into darkness.

McSkidy's Security Operations Centre (SOC) stays online on its backup generator. On her screens the bank, hospital and school have all stopped reporting, while the Grid Training Centre shows a single alert.

She cannot walk to every computer in town, and she does not need to, because every device, application and security tool keeps records of what it does. The SOC brings those records together in one place, where a single analyst can watch the whole town from one desk, and that idea is our starting point tonight.

## Learning Objectives
By the end of this room, we will be able to:

Explain what a Security Operations Centre (SOC) does
Describe how a Security Information and Event Management (SIEM) system collects logs from across a network and turns them into alerts
Recognise host and network log sources
Describe the difference between an event, a log, an alert and an incident
Identify the source and destination in a simple network record
Weigh an alert against its supporting context
Decide when suspicious activity should be escalated, and write a clear hand-off



## Notes
### Patrolling SIEM Wareville Watch
Normal event is displayed as:

Time: 08:02
Source: SCHOOL-LAPTOP-03
Destination: school.wareville.local
Action: Allowed

### Infodump

Time -> source -> destination -> action. SOC will see events like this, and can take action when they see fit


An event is a single thing that happened on a device or network, such as a login, a file being opened or a connection being made.
A log is a stored record of one or more events.
Events come form different sources

Host sources - endpoints, workstations, servers - could be a sign-in, file access etc.
Network sources - sit between devices and watch traffic that passes. Firewalls, proxies, DNS. 

Host logs tell us what happened on a machine, and network logs tell us what travelled between machines.

Every device sends records to the SIEM, this is log collection, or ingestion

Once the logs sit in one place, the SIEM correlates them and runs detection rules across them. A rule describes activity worth a person's attention, such as a sensitive system being accessed, sign-ins failing over and over, or a device reaching out to a destination it should not. When a rule matches, the SIEM raises an alert.

An alert is a signal that a rule has flagged selected activity for a person to check.
An incident is a security problem that has been confirmed and needs handling.


### Example Alert 1
Time:         08:05
Source:       MCSKIDY-SOC
Destination:  HOUSE-GENERATOR
Alert:        Generator controller accessed


Daily generator status check: 08:05

Marking as expected activity
- Correct


### Example Alert 2
Alert:  Grid controller heartbeat lost
Asset:  GRID-TRAIN-01
Raised: 08:15


Timeline:
Time	Source	Destination	Result
08:11	GRID-TRAIN-01	updates.wareville.local	Allowed
08:12	TBFC-LAPTOP-07	GRID-TRAIN-01	Test account sign-in
08:13	GRID-TRAIN-01	10.10.24.19	Allowed (three connections)
08:14	GRID-TRAIN-01	soc.wareville.local	Controller stopped sending its heartbeat

Approved destinations:
updates.wareville.local
soc.wareville.local

08:11	GRID-TRAIN-01	updates.wareville.local	Allowed - This was an approved destination

08:12	TBFC-LAPTOP-07	GRID-TRAIN-01	Test account sign-in - This doesn't tell us much, we don't know who used the laptop.

08:13	GRID-TRAIN-01	10.10.24.19	Allowed (three connections) - not on the approved list. Unapproved.

This connection was made three times, just before the heartbeat sensor stopped.

08:14	GRID-TRAIN-01	soc.wareville.local	Controller stopped sending its heartbeat

Escalating for investigation with the latter two events pinned.
- Correct

Writing hand-off for escalation
- A good hand-off keeps two things apart: what we observed and what we have concluded.

1. Affected Asset - GRID-TRAIN-01
2. Useful Observation - It contacted an unapproved destination three times before its heartbeat stopped
3. Next action - Escalate for further investigation

Flag earned - THM{EV1DENCE_B4_CL41MS}


## Lessons Learned
Host sources - endpoints, workstations, servers - could be a sign-in, file access etc.
Network sources - sit between devices and watch traffic that passes. Firewalls, proxies, DNS. 

An alert is a signal that a rule has flagged selected activity for a person to check.
An incident is a security problem that has been confirmed and needs handling.

A good hand-off keeps two things apart: what we observed and what we have concluded.

Template:
1. Affected Asset
2. Useful Observation
3. Next action
