**Advent room:** [Day 9 - Next Door Neighbour](../advent-calendar-2026/day-9-next-door-neighbour-IDOR.md)

## Insecure Direct Object Reference

IDOR stands for Insecure Direct Object Reference, which is a mouthful for a very simple idea. Websites keep your data in numbered slots, and they often put that number straight into the web address so the site knows which one to fetch. That number is the coat check ticket. It becomes an IDOR when the site fetches whatever number you ask for without ever checking whether it is yours. The number is sitting in the address bar, and you are allowed to type anything you like in there.

A web address carries instructions as well as a location. Everything before the ? says which page you want; everything after it tells that page what to show. Each instruction is a name and a value joined by =, and that pairing is called a parameter. Here the name is user_id and the value is 54, which is McSkidy's slot number. The page is not showing her account because she signed in as herself; it is showing her account because the address says 54.

Trying every number in turn is called enumeration. A person can do it by hand for a few accounts, but an attacker would write a short script to request every number from 1 upwards and save whatever comes back. A site with fifty thousand subscribers can be emptied in a couple of minutes this way, which is exactly how real-world breaches of millions of customer records have happened.

Two different checks need to happen when you ask a website for something, and they answer two different questions. Authentication asks "who are you?" and you answer it by logging in. Authorisation asks "are you allowed to have this specific thing?" and the site has to answer that one itself, every single time.

When a developer finds out their site has an IDOR, the tempting fix is to make the number harder to read. It does not work, and it is worth knowing why.

The first attempt is usually to disguise it. Instead of user_id=54, the site sends user_id=NTQ=, which certainly looks like it means something.

NTQ= is just the number 54 written in Base64, which is a way of rewriting data using a limited set of characters. It is a disguise, not a lock. Anything written in Base64 can be turned straight back with no password and no effort, either with the base64 -d command or by pasting it into the free web tool CyberChef.
