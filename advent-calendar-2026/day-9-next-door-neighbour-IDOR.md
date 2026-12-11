# Day 9: Next Door Neighbour — Broken Access Control

**Room:** [TryHackMe: IDOR](https://tryhackme.com/room/idor-aoc2026-n8fbmwsa5v) | **Difficulty:** Easy | **Date:** 11 December 2026 | **Tags:** web, access control

## Summary
McSkidy knows who she's dealing with now. The web focus, the way they work through a site endpoint by endpoint, the sheer cheek of it. The GET Bandits.

Which means the next question is how much damage they have already done, and the Gazette's subscriber portal is where she is most worried. Thousands of Wareville residents have accounts on it, with their names, addresses and payment details sitting inside. She still has her own subscriber login, so rather than wait to find out what the bandits managed, she is going to log in as herself and try the first thing they would have tried.

## Learning Objectives

- Explain what an IDOR is and why it happens.
- Recognise that identifiers are not access controls.
- Describe the importance of server-side authorisation checks.
- Explain why obscuring an identifier does not fix an access-control flaw.


## Notes

In the authorised room, the subscriber portal used a record identifier in the account URL. The application checked that a user was signed in but did not verify that the requested record belonged to that user. The response exposed another subscriber's personal information.

**Flag:** `THM{n3v3r_ch3ck3d_th3_t1ck3t}`

Encoding an identifier does not provide authorisation. For example, Base64 is an encoding format, not encryption; it should never be treated as a security control.

## Debrief

The room demonstrated broken access control: the application trusted a record reference without checking whether the signed-in user was permitted to view it.

The essential lesson is to enforce authorisation on the server for every requested record. Test access-control behaviour only in an authorised lab or assessment.




## Lessons Learned

- **IDOR:** An application has an IDOR when it uses a client-supplied object reference without checking whether the signed-in user may access that object.
- **Request parameters:** A URL may contain parameters that influence which resource an application retrieves. Treat every client-supplied value as untrusted.
- **Enumeration risk:** Predictable identifiers can make it easier to discover records. Applications must still prevent unauthorised access, regardless of how easy an identifier is to guess.
- **Authentication and authorisation:** Authentication establishes who a user is; authorisation determines which resources that user may access. Check authorisation on the server for every request.
- **Identifier design:** Encoding or replacing an identifier with a random value does not remove the need for server-side authorisation checks.