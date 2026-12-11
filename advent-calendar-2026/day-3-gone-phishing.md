# Day 3: Gone Phishing — Phishing Basics

**Room:** [TryHackMe: Phishing Basics](https://tryhackme.com/room/phishing-aoc2026-o2380uhfet) | **Difficulty:** Easy | **Date:** 5 December 2026 | **Tags:** phishing, social engineering

## Summary
### A Deserted Town
McSkidy runs the security operations centre for TBFC, whose headquarters sit on wareville.thm. She is, on most days, the town's one-woman defence team. This morning she is something else entirely: the only person left. Every monitor on her wall is lit up with the same alert, malicious traffic hammering the town's systems, and there is nobody around to help her deal with it.

So where did everyone go? The answer sat in every inbox in town the day before. An email, personalised to each recipient, offering something no one wanted to refuse: a fully paid December off, courtesy of their employer. Take the whole holiday season. Enjoy it. You have earned it.

Every resident of Wareville read that email. Every resident believed it. And every resident, from the bank tellers to the hospital staff to the local police, packed a bag and left town. Everyone did exactly what the email asked.

Everyone except McSkidy.

### One Email, One Empty Town
Here is the part worth sitting with for a moment. This was not a break-in. Nobody smashed a firewall or cracked a password to empty Wareville. There was no clever piece of code that forced anyone out of their home. There was just a message, and a town full of ordinary people who trusted it.

That message was a phishing email, and phishing is the reason we are here. It is not a problem that only lands on giant corporations or important people. It arrives in the inboxes of regular people going about a normal day, and it works precisely because those people are busy, trusting, and human.

## Learning Objectives

- Explain what phishing is and why it can be effective.
- Identify common warning signs in suspicious messages.
- Describe safe ways to verify a sender and preview a link.

Over the next few tasks, we will learn why phishing can fool people and how to recognise it. By the end, you will work through the inbox that emptied the town.

But first, one question. How could a single email convince an entire town, every last resident, to pack up and leave? That is exactly where we begin in the next task.


## Notes
### Potential Phishing 1: Internal Newsletter
TBFC Comms Team
comms@wareville.thm
Fri, 04 Dec 2026 10:00
Dear Team,

Here's your monthly roundup: this month's wins, a few upcoming events, and the holiday office schedule.

As always, reach out to Comms if there's something you'd like to see covered next month.

- **Assessment:** Legitimate; the sender and message are consistent with an internal newsletter.
- **Result:** Correct.


### Potential Phishing 2: Unsolicited Offer
TBFC Rewards & Perks
promo@fanbundle-rewards.info
Thu, 03 Dec 2026 16:41
Dear Valued Employee,

As a thank you to TBFC staff, we're giving away a limited run of World Cup 2026 fan bundles this week.

Claim yours before the offer closes tonight. Once the bundles run out, we won't be able to send more.

- **Assessment:** Phishing; the unfamiliar domain, generic greeting and urgent offer are warning signs.
- **Result:** Correct.


### Potential Phishing 3: Renewal Message
TBFC Cloud Drive Billing
billing@cloud-tbfc-renew.info
We Spotted Unusual Activity on Your TBFC Cloud Account
Wed, 09 Dec 2026 14:47
Hello,

Our systems flagged some unusual activity on your TBFC Cloud account earlier today. As a courtesy, we're offering 80% off your renewal if you confirm your subscription within the next few hours.

If you'd rather not renew, your access will be suspended once the review period ends, and any files tied to the account may become unrecoverable.

Renewal reference: TBFC-8821
Discount expires: tonight

TBFC Cloud Billing Team

- **Assessment:** Phishing; the large discount and short deadline create pressure, despite a consistent display name and link domain.
- **Result:** Correct.


### Potential Phishing 4: Scheduled Maintenance
TBFC IT Helpdesk
helpdesk@wareville.thm
Scheduled Maintenance This Weekend, No Action Needed
Thu, 03 Dec 2026 15:45
Hi McSkidy,

We're carrying out routine maintenance Saturday night.

You may see a brief service interruption, but there's nothing you need to do on your end.

- **Assessment:** Legitimate; the sender is consistent with the organisation and the message makes no unusual request.
- **Result:** Correct.


### Potential Phishing 5: Storage Upgrade
TBFC Cloud Drive
sales@cloud-storage-upgrade.web.id
Upgrade to 250GB Storage Today
Tue, 01 Dec 2026 09:10

Dear Customer,

Your TBFC Cloud storage is almost full.

Upgrade to 250GB today at a discounted rate before this offer ends.

- **Assessment:** Phishing; the sender domain is unrelated to TBFC.
- **Result:** Correct.

### Potential Phishing 6: Delivery Notice
Wareville Parcel Post
tracking@parcel-post-updates.info
Your Order Has Shipped, Track Your Package
Thu, 10 Dec 2026 15:22
Hi,

Good news, your order has shipped and is on its way.

Track your package now so you don't miss the delivery window.

- **Assessment:** Phishing; the sender domain is not associated with Wareville.
- **Result:** Incorrect in the room; the message was phishing.


### Potential Phishing 7: Redelivery Fee
Wareville Parcel Post
delivery@warevile-post.thm
Missed Delivery: Your Package Needs a Redelivery Fee
Sun, 06 Dec 2026 08:47
Dear Customer,

Our courier tried to deliver your package today, but nobody was home to receive it.

Your package is now being held at the depot. Pay a small redelivery fee below to have it sent out again.

- **Assessment:** Phishing; the lookalike domain omits a letter from `wareville`.
- **Result:** Incorrect in the room; the message was phishing.


### Potential Phishing 8: Password Expiry
TBFC IT Support
it-support@wareville.thm
Your TBFC Password Expires in 3 Days
Mon, 07 Dec 2026 08:00

Hi McSkidy,

Your TBFC network password is set to expire in 3 days under our standard rotation policy.

Update it before then to avoid getting locked out. If you've already changed it recently, you can ignore this message.

- **Assessment:** Legitimate in the room; the domain is correct and the message is addressed by name.
- **Result:** Incorrect in the room; I marked it as phishing.


### Potential Phishing 9: Business Opportunity
Marcus Reyes
marcus.reyes.bizdev@gmail.thm
Business Development Opportunity
Wed, 02 Dec 2026 10:30

Hello,

Hope you're doing well. I'm putting together a small team for a paid business development project, a few hours a week, fully remote.

If you're interested, just reply with your resume and a good time to chat this week.

- **Assessment:** Phishing; the unsolicited offer came from an unrecognised sender.
- **Result:** Correct.

### Potential Phishing 10: Office Supplies
TBFC Facilities
facilities@wareville.thm
Office Supplies Delivery Confirmation, Received at Front Desk
Sat, 05 Dec 2026 13:20

Hi McSkidy,

Your recent office supplies order has arrived and is being held at the front desk for pickup.

Let Facilities know if you'd like it delivered to your desk instead.

- **Assessment:** Legitimate; the sender and domain are recognised, and the message is addressed by name.
- **Result:** Correct.


### Potential Phishing 11: Meeting Invitation
Alicia Moreno
alicia.moreno@wareville.thm
Invite: 1:1 Catch-Up, Thursday 10am
Sun, 06 Dec 2026 18:05

Hi McSkidy,

Sending over our regular 1:1 for Thursday at 10am. Let me know if that time no longer works for you.

- **Assessment:** Legitimate; the sender is recognised, the message is routine and there is no urgent request.
- **Result:** Correct.


## Lessons Learned

- **Authority:** A message that appears to come from an employer or manager can encourage people to comply without checking.
- **Tempting offers:** Unexpected rewards can lower a reader's guard.
- **Urgency:** Time pressure can discourage people from pausing to verify a request.
- **Sender details:** Check the actual sender address, not just the display name.
- **Lookalike domains:** Compare domain names carefully; a small character change can be easy to miss.
- **Masked links:** The visible link text may differ from its destination. Preview the destination without opening it.
- **Generic greetings:** An impersonal greeting may indicate a bulk message, although it is not proof of phishing on its own.
- **Safe checking:** On a desktop, hover over a link to preview its destination. On a phone, press and hold to preview it. If unsure, navigate to the organisation's official site independently or contact it through a known channel.
