# Day 9 - Next Door Neighbour
**Link:** https://tryhackme.com/room/idor-aoc2026-n8fbmwsa5v
**Difficulty:** Easy | **Date:** 2026-12-11 | **Tags:** web, privesc

## Summary
McSkidy knows who she's dealing with now. The web focus, the way they work through a site endpoint by endpoint, the sheer cheek of it. The GET Bandits.

Which means the next question is how much damage they have already done, and the Gazette's subscriber portal is where she is most worried. Thousands of Wareville residents have accounts on it, with their names, addresses and payment details sitting inside. She still has her own subscriber login, so rather than wait to find out what the bandits managed, she is going to log in as herself and try the first thing they would have tried.

## Learning Objectives
Understand what an IDOR is and why it happens
Spot a number in a web address that you are allowed to change
Read another user's private data by changing it
Understand why hiding the number does not fix anything


## Notes



## Lessons Learned

Theory: IDOR stands for Insecure Direct Object Reference, which is a mouthful for a very simple idea. Websites keep your data in numbered slots, and they often put that number straight into the web address so the site knows which one to fetch. That number is the coat check ticket. It becomes an IDOR when the site fetches whatever number you ask for without ever checking whether it is yours. The number is sitting in the address bar, and you are allowed to type anything you like in there.
