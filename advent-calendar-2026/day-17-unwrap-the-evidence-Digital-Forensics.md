# Day 17 - Unwrap the Evidence
**Link:** - https://tryhackme.com/room/digitalforensics-aoc2026-0hl4xr6ed8
**Difficulty:** Easy | **Date:** 2026-12-02 | **Tags:** web, privesc

## Summary
The lights are out across Wareville. The GET Bandits have cut the power, and McSkidy's SOC hall is running on a dying backup generator. In the dark, she manages to recover a single file the bandits left behind on a machine at the power grid, but it is damaged, and nothing will open it.

That file is the only lead. Hidden inside it is the intel McSkidy needs to strike back and switch the town's power back on. Your job, as her last line of defence, is to bring that file back to life and pull out every secret it is hiding.

This is digital forensics: the art of examining a file the way a detective examines a crime scene, looking for what was left behind, what was hidden, and what it can tell us about what happened.

## Learning Objectives
- Understand how a computer really identifies a file, and why a file can appear "broken"

- Repair a corrupted file by hand and open it

- Read the hidden information a file remembers about itself

- Uncover and extract data secretly hidden inside a file

## Notes

Attackers may corrupt a file on purpose to make it un-readable. These files can be recovered. 

Files, and even their extensions, can be tampered with and renamed to make them appear different, such as a pdf being named .jpg.

A hidden signature called 'magic bytes', usually named the 'file signature', forensic tools can read to identify the actual file type, no matter what the name says.

The start of a file is an 'ID card', and every file type has a different 'ID'.

|File Type | Magic Bytes (Hex) | Readable Marker|
|---|---|---|
|JPEG image	FF D8 FF	JFIF / Exif|
|PNG image	89 50 4E 47	PNG|
|PDF document	25 50 44 46	%PDF|
|ZIP archive	50 4B 03 04	PK|



## Lessons Learned
