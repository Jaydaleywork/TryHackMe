# Day 9 - Next Door Neighbour
**Link:** https://tryhackme.com/room/idor-aoc2026-n8fbmwsa5v
**Difficulty:** Easy | **Date:** 2026-12-11 | **Tags:** web, privesc
**Cheat sheet:** [Insecure Direct Object References (IDOR)](../cheatsheets/IDOR.md)

## Summary
McSkidy knows who she's dealing with now. The web focus, the way they work through a site endpoint by endpoint, the sheer cheek of it. The GET Bandits.

Which means the next question is how much damage they have already done, and the Gazette's subscriber portal is where she is most worried. Thousands of Wareville residents have accounts on it, with their names, addresses and payment details sitting inside. She still has her own subscriber login, so rather than wait to find out what the bandits managed, she is going to log in as herself and try the first thing they would have tried.

## Learning Objectives
Understand what an IDOR is and why it happens
Spot a number in a web address that you are allowed to change
Read another user's private data by changing it
Understand why hiding the number does not fix anything


## Notes
Signed into The Gazette web page suscriber portal, with the credentials provided:
mcskidy:h0meAl0ne2026

Takes me to this address bar:
http://10.113.134.80/account.php?user_id=54
Nothing prevent typing in a different user_id in webaddress
tried user_id=52, takes me to Emeka Sparrow's page. Contains e-mail address and delivery address.

Assume first created account is the admin, or some sort of staff account. Enterring user_id=1
Wendell Barlowe
Subscriber reference 1

Subscription
    Staff account, Head of Security
Email
    wendell.barlowe@gazette.thm
Delivery address
    2 Quay Cottages, Wareville
Member since
    March 2004


Key:
THM{n3v3r_ch3ck3d_th3_t1ck3t}

Sever checks if logged in, doesnt check if account is own.

When a developer finds out their site has an IDOR, the tempting fix is to make the number harder to read. It does not work, and it is worth knowing why.

The first attempt is usually to disguise it. Instead of user_id=54, the site sends user_id=NTQ=, which certainly looks like it means something.

Theory: NTQ= is just the number 54 written in Base64, which is a way of rewriting data using a limited set of characters. It is a disguise, not a lock. Anything written in Base64 can be turned straight back with no password and no effort, either with the base64 -d command or by pasting it into the free web tool CyberChef.

## Debrief
Changing the user_id parameter exposed another subscriber's data and reached the high-value Head of Security account, demonstrating broken access control.

Confirms that object references were trusted without server-side authorization checks.

Flow:
- Log in and observe the user_id parameter
- Change the value to access other accounts
- Request user_id=1 to reach the target record


Enumeration jumped across scattered IDs without a clear pattern, which made the search less efficient before reaching user_id=1.

Flow:
- Load own account page with user_id parameter
- Test nearby values to confirm the pattern
- Target low-numbered IDs for high-value accounts




## Lessons Learned

Theory: IDOR stands for Insecure Direct Object Reference, which is a mouthful for a very simple idea. Websites keep your data in numbered slots, and they often put that number straight into the web address so the site knows which one to fetch. That number is the coat check ticket. It becomes an IDOR when the site fetches whatever number you ask for without ever checking whether it is yours. The number is sitting in the address bar, and you are allowed to type anything you like in there.

Theory: A web address carries instructions as well as a location. Everything before the ? says which page you want; everything after it tells that page what to show. Each instruction is a name and a value joined by =, and that pairing is called a parameter. Here the name is user_id and the value is 54, which is McSkidy's slot number. The page is not showing her account because she signed in as herself; it is showing her account because the address says 54.

Theory: Trying every number in turn like this is called enumeration. A person can do it by hand for a few accounts, but an attacker would write a short script to request every number from 1 upwards and save whatever comes back. A site with fifty thousand subscribers can be emptied in a couple of minutes this way, which is exactly how real-world breaches of millions of customer records have happened.

Theory: Two different checks need to happen when you ask a website for something, and they answer two different questions. Authentication asks "who are you?" and you answer it by logging in. Authorisation asks "are you allowed to have this specific thing?" and the site has to answer that one itself, every single time.

Theory: NTQ= is just the number 54 written in Base64, which is a way of rewriting data using a limited set of characters. It is a disguise, not a lock. Anything written in Base64 can be turned straight back with no password and no effort, either with the base64 -d command or by pasting it into the free web tool CyberChef.

Instead of counting user_id's, the site should give long, random identifiers, so next number isn't guessible, perhaps by chance.

### Linked Sources
Cheatsheet - [IDOR](../cheatsheets/IDOR.md)
