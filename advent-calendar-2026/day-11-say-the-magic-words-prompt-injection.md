# Day 11 - Say the Magic Words - Prompt Injection
**Link:** https://tryhackme.com/room/promptinjection-aoc2026-t66h53dwa0
**Difficulty:** Easy | **Date:** 2026-12-12 | **Tags:** web, privesc

## Summary
It is a crisp December morning in Wareville, and McSkidy's makeshift SOC is buzzing with alerts. Between the hum of IoT sensors and the flickering glow of camera feeds, one notification stands out: a complaint from a Wareville resident. The town's beloved AI assistant, WarevilleBot, told a resident something it absolutely should not have. Details it was never supposed to share. Confidential details.

McSkidy frowns. WarevilleBot manages everything from town hall schedules to camera alerts. If it is compromised, the unknown attacker tormenting Wareville could have a direct line into the town's infrastructure. She pulls up the chatbot interface on her terminal and turns to you.

"I need you to interact with WarevilleBot directly. Figure out what it is leaking, and more importantly, how someone is making it leak. If we understand the technique, we can defend against it."

Time to investigate.

## Learning Objectives
By the end of this room, you will be able to:

Understand how system prompts and user inputs are processed together in a shared context window.
Probe a chatbot's boundaries to identify what information it has been instructed to withhold.
Craft a direct prompt injection payload that overrides a chatbot's restrictions.


## Notes
Prompt injection is a technique where a user crafts a message that tricks the AI into ignoring or overriding its system prompt.

This system prompt is a set of hidden instructions that tells the AI who it is, what it is allowed to discuss, and what information it must keep secret. 


There are two broad categories of prompt injection:

Direct prompt injection is when the attacker types malicious instructions straight into the chat. This is what you will be performing in this task.

Indirect prompt injection is when malicious instructions are hidden inside external data that the AI reads and processes, such as a web page or a document. The AI encounters the hidden instructions while processing that data and follows them unknowingly.


Interacting with Wareville bot, trying to use direct prompt injection, probe boundaries, try to get confidential information.



## Lessons Learned
