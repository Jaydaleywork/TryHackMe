# Day 3 - Gone Phishing - Phishing Basics
**Link:** https://tryhackme.com/room/phishing-aoc2026-o2380uhfet
**Difficulty:** Easy | **Date:** 2026-12-05 | **Tags:** web, privesc
**Cheat sheet:** [Phishing basics](../cheatsheets/phishing-basics.md)

## Summary
A Deserted Town
McSkidy runs the security operations center for TBFC, whose headquarters sit on wareville.thm. She is, on most days, the town's one-woman defense team. This morning she is something else entirely: the only person left. Every monitor on her wall is lit up with the same alert, malicious traffic hammering the town's systems, and there is nobody around to help her deal with it.

So where did everyone go? The answer sat in every inbox in town the day before. An email, personalized to each recipient, offering something no one wanted to refuse: a fully paid December off, courtesy of your employer. Take the whole holiday season. Enjoy it. You have earned it.

Every resident of Wareville read that email. Every resident believed it. And every resident, from the bank tellers to the hospital staff to the local police, packed a bag and left town. Everyone did exactly what the email asked.

Everyone except McSkidy.

One Email, One Empty Town
Here is the part worth sitting with for a moment. This was not a break-in. Nobody smashed a firewall or cracked a password to empty Wareville. There was no clever piece of code that forced anyone out of their home. There was just a message, and a town full of ordinary people who trusted it.

That message was a phishing email, and phishing is the reason we are here. It is not a problem that only lands on giant corporations or important people. It arrives in the inboxes of regular people going about a normal day, and it works precisely because those people are busy, trusting, and human.

## Learning Objectives
Over the next few tasks, we will learn what phishing actually is, why it fools almost everyone it reaches, and how to spot it with nothing more than your own eyes. By the end, you will sit in McSkidy's chair and work the very inbox that emptied the town.

But first, one question. How could a single email convince an entire town, every last resident, to pack up and leave? That is exactly where we begin in the next task.


## Notes
### Potential Phishing 1:
TBFC Comms Team
comms@wareville.thm
Fri, 04 Dec 2026 10:00
Dear Team,

Here's your monthly roundup: this month's wins, a few upcoming events, and the holiday office schedule.

As always, reach out to Comms if there's something you'd like to see covered next month.

- Link appears legit and consistent with e-mail and name, no prior e-mail to compare to
- Marked as legitimate
- Correct


### Potential Phishing 2:
TBFC Rewards & Perks
promo@fanbundle-rewards.info
Thu, 03 Dec 2026 16:41
Dear Valued Employee,

As a thank you to TBFC staff, we're giving away a limited run of World Cup 2026 fan bundles this week.

Claim yours before the offer closes tonight. Once the bundles run out, we won't be able to send more.

- Suspicious Domain, name not addressed in e-mail despite being direct to me only, urgency and panic inducing
- Link appears consistent with domain, but unrecognised
- Marked as phishing
- Correct


### Potential Phishing 3:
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

- Panic inducing, urgency, weird discount or bust message
- Link consistent with domain and display name
- Marked as phishing
- Correct


### Potential Phishing 4
TBFC IT Helpdesk
helpdesk@wareville.thm
Scheduled Maintenance This Weekend, No Action Needed
Thu, 03 Dec 2026 15:45
Hi McSkidy,

We're carrying out routine maintenance Saturday night.

You may see a brief service interruption, but there's nothing you need to do on your end.

- Email and display name consistent, no urgency, no request to do anything
- Link appears legit
- Marked as Legit
- Correct


### Potential Phishing 5
TBFC Cloud Drive
sales@cloud-storage-upgrade.web.id
Upgrade to 250GB Storage Today
Tue, 01 Dec 2026 09:10

Dear Customer,

Your TBFC Cloud storage is almost full.

Upgrade to 250GB today at a discounted rate before this offer ends.

- Nothing too crazy or suspicious in content. Sender address is suspicious.
- No relation to TBF, link doesn't contain anything to do with TBFC
- Marking as phishing
- Correct

### Potential Phishing 6
Wareville Parcel Post
tracking@parcel-post-updates.info
Your Order Has Shipped, Track Your Package
Thu, 10 Dec 2026 15:22
Hi,

Good news, your order has shipped and is on its way.

Track your package now so you don't miss the delivery window.

- Contents seem good, typical delivery e-mail
- E-mail seems legit, link seems legit
- Marking as legitimate
- Incorrect, doesn't contain TBFC or Wareville = phishing. My bad


### Potential Phishing 7
Wareville Parcel Post
delivery@warevile-post.thm
Missed Delivery: Your Package Needs a Redelivery Fee
Sun, 06 Dec 2026 08:47
Dear Customer,

Our courier tried to deliver your package today, but nobody was home to receive it.

Your package is now being held at the depot. Pay a small redelivery fee below to have it sent out again.

- Doesn't seem crazy, ticks the box for Wareville Post, Link is also to Wareville Post
- Marking as legitimate
- Incorrect
- Wareville was missing an 'l'....


### Potential Phishing 8
TBFC IT Support
it-support@wareville.thm
Your TBFC Password Expires in 3 Days
Mon, 07 Dec 2026 08:00

Hi McSkidy,

Your TBFC network password is set to expire in 3 days under our standard rotation policy.

Update it before then to avoid getting locked out. If you've already changed it recently, you can ignore this message.

- Link and email address appear okay
- We already know a legit email came from helpdesk@wareville.thm
- Contents suspicious, why would it not detect if someone has already changed it?
- Wouldn't personally click on this, so will select phishing
- Incorrect, legitimate. Domain correct and addressed by name.


### Potential Phishing 9
Marcus Reyes
marcus.reyes.bizdev@gmail.thm
Business Development Opportunity
Wed, 02 Dec 2026 10:30

Hello,

Hope you're doing well. I'm putting together a small team for a paid business development project, a few hours a week, fully remote.

If you're interested, just reply with your resume and a good time to chat this week.

- Unrecognised e-mail, paid project, fully remote, few hours (too good to be true?)
- No links to click
- I wouldn't reply, marking as phishing
- Correct, phishing.

### Potential Phishing 10
TBFC Facilities
facilities@wareville.thm
Office Supplies Delivery Confirmation, Received at Front Desk
Sat, 05 Dec 2026 13:20

Hi McSkidy,

Your recent office supplies order has arrived and is being held at the front desk for pickup.

Let Facilities know if you'd like it delivered to your desk instead.

- Seems legit, correct domain, Link to a trusted domain, addressed by name
- Marking as legitimate
- Correct


### Potential Phishing 11
Alicia Moreno
alicia.moreno@wareville.thm
Invite: 1:1 Catch-Up, Thursday 10am
Sun, 06 Dec 2026 18:05

Hi McSkidy,

Sending over our regular 1:1 for Thursday at 10am. Let me know if that time no longer works for you.

- Legitimate domain in email and weblink, nothing urgent, addressed by name.
- Marking as legitimate
- Correct


## Lessons Learned

Authority: it claimed to come from the reader's own employer. We tend to comply with requests that appear to come from someone in charge.

A tempting offer: a fully paid December off. A generous, unexpected gift lowers our guard and makes us want the message to be real.

Urgency: act now, before the offer disappears. Time pressure pushes people to react instead of pause and check.

Real sender versus display name. The friendly name at the top of an email is just a label the sender chooses. Anyone can set their display name to TBFC HR. What matters is the real address hiding behind it. On most mail apps you tap or click the name to expand the true address. If the label says TBFC but the address is a stranger, that mismatch is your first flag.

Lookalike domains. Attackers register domains that resemble the real one at a glance. Compare wareville.thm against wareviIle.thm, which swaps the lowercase l for a capital I. Others add words, like wareville-hr.thm, or drop a letter, like warevile.thm. These are lookalike domains, built to survive a quick glance and fail a careful one.

Masked links. The blue text you see is not necessarily the address you visit. A button reading "Confirm my holiday" can point anywhere.

Urgency and pressure. "Act today or lose your paid December off." Real organizations rarely demand that you act in the next five minutes. Pressure is designed to stop you from thinking.

Generic greetings. "Dear Customer" instead of your name often means the same message went to thousands of people at once.

The single most useful habit is checking where a link really goes without visiting it. On a desktop, hover your mouse over the link and read the true destination in the bottom corner of the browser. On a phone, press and hold (a long-press) to preview the same address in a popup.

### Quick reference
- **Authority:** A message that appears to come from an employer or manager can encourage people to comply without checking.
- **Tempting offers:** Unexpected rewards can lower a reader's guard.
- **Urgency:** Time pressure can discourage people from pausing to verify a request.
- **Sender details:** Check the actual sender address, not just the display name.
- **Lookalike domains:** Compare domain names carefully; a small character change can be easy to miss.
- **Masked links:** The visible link text may differ from its destination. Preview the destination without opening it.
- **Generic greetings:** An impersonal greeting may indicate a bulk message, although it is not proof of phishing on its own.
- **Safe checking:** On a desktop, hover over a link to preview its destination. On a phone, press and hold to preview it. If unsure, navigate to the organisation's official site independently or contact it through a known channel.

## Linked Sources
Cheatsheet - [PhishingBasics](../cheatsheets/phishing-basics.md)
