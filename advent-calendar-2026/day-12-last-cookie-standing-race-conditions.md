# Day 12 - Last Cookie Standing - Race Conditions
**Link:** https://tryhackme.com/room/raceconditions-aoc2026-k7m4qz9x2p
**Difficulty:** Easy | **Date:** 2026-12-14 | **Tags:** web, privesc

## Summary
McSkidy’s Christmas season is not going as planned. Wareville should be full of lights, music, hot drinks, and last-minute gift shopping. Instead, the streets are quiet, the SOC Hall glows in the darkness, and suspicious web traffic moves across the town like footprints in fresh snow.

At first, the attacks seemed random: hidden pages, broken access controls, suspicious login attempts, and unusual web requests. As more alerts arrive, however, a pattern begins to emerge. The GET Bandits are systematically working through Wareville’s web applications, testing them endpoint by endpoint.

The portal helps McSkidy review suspicious activity reports during the ongoing holiday incident. Its AI-assisted incident reviewer classifies each report and recommends whether a temporary investigation token should be issued. Under normal conditions, each report should receive only one token.

However, the portal records reveal something unusual: a single report has generated multiple valid investigation tokens. Rather than bypassing security checks, the GET Bandits exploited a timing flaw in the backend's token-generation process.

This is a race condition, where concurrent requests can pass the same validation before the system updates its state, allowing an operation intended to occur once to execute multiple times.

In this room, you will help McSkidy investigate how the GET Bandits exploited this vulnerability to generate multiple investigation tokens from a single report.

## Learning Objectives
By the end of this room, you will be able to:

Explain how race conditions occur when concurrent requests access and modify the same backend state.
Identify the sensitive web request responsible for issuing an investigation token.
Use a Python script to test an endpoint with concurrent requests and confirm vulnerable behaviour.


## Notes
## Recon
## Enumeration
## Exploitation / Foothold
## Privilege Escalation
## Key Commands

## Lessons Learned
