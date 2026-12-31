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
|JPEG image |	FF D8 FF | JFIF / Exif|
|PNG image | 89 50 4E 47	| PNG|
|PDF document	| 25 50 44 46	| %PDF|
|ZIP archive| 	50 4B 03 04	| PK|


If you damage the first few bytes of a file, every program will check the signature and fail to read it, despite all the data inside it being perfectly intact. 

Sometimes, only part of the signature is damaged, so some of the original magic bytes survive. These can be matched against the above table. In a case where all magic bytes are damaged, the readable marker can be observed, refer to right-hand side of table above. With the readable marker, the full signature can be repaired.

### Walkthrough example
We encounter a corrupted file, no extension, first step is to ask the system to identify it using the file command.

`file suspect_file`

`data`

This is the systems way of saying 'no idea mate'. This means the file **has** been tampered with.

`xxd` can be used to analyse the raw bytes. This displays a file as raw hexadecimal on the left and readable text on the right. This allows inspection of files byte by byte.

`xxd suspect_file | head -2`

```
user@tryhackme:~$ xxd suspect_file | head -2
00000000: 0050 4446 2d31 2e37 0a25 c3a4 c3bc c3b6  .PDF-1.7.%......
00000010: c39f 0a32 2030 206f 626a 0a3c 3c2f 4c65  ...2 0 obj.<</Le
```

In the above example, only the first byte was wiped to 00. The rest of the signature survived. Bytes 50, 44 46 remain. Referencing the earlier table, the hexadecimal matches the PDF document example, 25 50 44 46.

This is repaired using a hex editor called hexedit. This lets you view and directly change individual bytes of a file. 

`hexedit file`

The cursor will start on the very first byte, the arrow keys can be used to move to the byte you want to change, then type the new hexadecimal value.

Ctrl + X to exit, then Y to save changes. Leave without saving = Ctrl + C


### Actual walkthrough
File on desktop exists, grid_dump, no extension. Doesn't open. Directory is /home/ubuntu/Desktop/grid_dump

Opened terminal, need to change directory from my home folder.

`cd Desktop`

`ls`


`grid_dump`


`file grid_dump`

`data`

File corrupted. 

`hexedit grid_dump` 

```
00000000   00 00 00 E0  00 10 4A 46  49 46 00 01  01 00 00 00  ......JFIF......
00000010   00 00 00 00  FF E1 01 36  45 78 69 66  00 00 4D 4D  .......6Exif..MM
00000020   00 2A 00 00  00 08 00 06  01 1A 00 05  00 00 00 01  .*..............
00000030   00 00 00 56  01 1B 00 05  00 00 00 01  00 00 00 5E  ...V...........^
00000040   01 28 00 03  00 00 00 01  00 01 00 00  02 13 00 03  .(..............
00000050   00 00 00 01  00 01 00 00  87 69 00 04  00 00 00 01  .........i......
00000060   00 00 00 66  88 25 00 04  00 00 00 01  00 00 00 BC  ...f.%..........
00000070   00 00 00 00  00 00 00 00  00 00 00 01  00 00 00 00  ................
00000080   00 00 00 01  00 05 90 00  00 07 00 00  00 04 30 32  ..............02
00000090   33 32 90 03  00 02 00 00  00 14 00 00  00 A8 91 01  32..............
000000A0   00 07 00 00  00 04 01 02  03 00 A0 00  00 07 00 00  ................
000000B0   00 04 30 31  30 30 A0 01  00 03 00 00  00 01 FF FF  ..0100..........
000000C0   00 00 00 00  00 00 32 30  32 36 3A 31  32 3A 31 35  ......2026:12:15
000000D0   20 30 33 3A  34 37 3A 32  32 00 00 05  00 00 00 01   03:47:22.......
000000E0   00 00 00 04  02 03 00 00  00 01 00 02  00 00 00 02  ................
000000F0   4E 00 00 00  00 02 00 05  00 00 00 03  00 00 00 FE  N...............
00000100   00 03 00 02  00 00 00 02  57 00 00 00  00 04 00 05  ........W.......
00000110   00 00 00 03  00 00 01 16  00 00 00 00  00 00 00 33  ...............3
00000120   00 00 00 01  00 00 00 1E  00 00 00 01  00 00 02 9A  ................
00000130   00 00 00 19  00 00 00 00  00 00 00 01  00 00 00 07  ................
00000140   00 00 00 01  00 00 03 EA  00 00 00 19  FF DB 00 43  ...............C
00000150   00 01 01 01  01 01 01 01  01 01 01 01  01 01 01 01  ................
00000160   01 01 01 01  01 01 01 01  01 01 01 01  01 01 01 01  ................
---  grid_dump       --0x0/0x92B42--0%-----------------------------------------
```

File type `00 00 00 E0 JFIF` - Not a known file signature, readable marker is `JFIF`. This is the marker for `JPEG`.

Changing `00 00 00` to `FF D8 FF`

`Ctrl + x, Y`

File now readable.

Looks like a factory or plant, it says `OPERATION-BLACKOUT` across it.


### Walkthrough Example

Files contain metadata (data about data), for images this could contain the exact moment it was taken, what device it was taken on, and sometimes even the co-ordinates of the location.

For photos, meta is stored in EXIF (Exchangeable Image File Format), cameras and phones automatically write into every picture.

`exiftool` is used to read EXIF metadata. This reads and displays the hidden metadata inside a file. It is a tool used in real investigations, to establish timelines and place a suspect.

The tool can find a long list of metadata, some handy tools are `-DateTimeOriginal` and `-GPSPosition`, so `exiftool -DateTimeOriginal -GPSPosition`


Ran `exiftool grid_dump -GPSPosition -c "%.6f"`

Returned ` GPS Position                    : 51.507400 N, 0.127800 W`

W = -, so 0.127800 becomes -0.127800

51.507400, -0.127800

Entering this into Google Maps returns:

GV4C+XV4 London, a roundabout at Trafalgar Square in London.


Ran `exiftool grid_dump -DateTimeOriginal`

Returned `Date/Time Original              : 2026:12:15 03:47:22`


### Finding Hidden Text

`strings` is used to scan through a file's raw bytes and print out anything that forms a readable text,  ignoring the rest. 

```
user@tryhackme:~$ strings captured_image.jpg
JFIF
Exif
[... many lines of file data that are not useful to us ...]
secret_note.txt
secret_note.txt
REDACTED SECRET NOTE
```

This reveals a note to someone, and a secret file named secret_note.txt

This would strongly suggest a secret note is imbedded into the file.

`binwalk` searches through a file looking for the signatures of other files buried inside it.

Example image scanned:
```
user@tryhackme:~$ binwalk captured_image.jpg

DECIMAL       HEXADECIMAL     DESCRIPTION
--------------------------------------------------------------------------------
0             0x0             JPEG image data, JFIF standard 1.01
12            0xC             TIFF image data, little-endian
54321         0xD431          Zip archive data, name: secret_note.txt
```

First line confirms the file begins as a JPEG image. The second line the TIFF data, is just part of the photo's own metadata, nothing hidden. The third line reveals a ZIP Archive, with a hidden file secret_note.txt

If this file is unprotected, we can extract it directly with `unzip`

```
user@tryhackme:~$ unzip captured_image.jpg
Archive:  captured_image.jpg
warning [captured_image.jpg]:  54321 extra bytes at beginning or within zipfile
  (attempting to process anyway)
 extracting: secret_note.txt
 ```

 The hidden file is now extracted and can be read. If a zipped folder is protected, binwalk will often describe the archive as encrypted, and unzip will not open it.

 For protected folders, `unzip -P thepassword file.jpg`. Password will need to be found


### Actual Walkthrough
Ran `cd Desktop`

Ran `binwalk grid_dump`

Returned:
```
DECIMAL       HEXADECIMAL     DESCRIPTION
--------------------------------------------------------------------------------
30            0x1E            TIFF image data, big-endian, offset of first image directory: 8
600587        0x92A0B         Zip archive data, encrypted at least v2.0 to extract, compressed size: 86, uncompressed size: 75, name: orders.txt
600837        0x92B05         End of Zip archive, footer length: 22
```

ZIP file resides in image.

File inside is `orders.txt`, is encrypted

Ran `strings grid_dump`

A lot of data returned, but notably:

`GETBandits note: vault key is bl4ck0ut`

Ran `unzip -p bl4ck0ut orders.txt`

Nothing happened

Ran `unzip -p bl4ck0ut grid_dump`

Nothing happened

Using `cat orders.txt` since unzipped grid_dump with password

`No such file or directory`

Ran `ls`

grid_dump  mate-terminal.desktop

Ran `unzip -P bl4ck0ut grid_dump` - previous -p wasn't capitalised, which could've caused the 0 results.

Returned 
```
Archive:  grid_dump
warning [grid_dump]:  600587 extra bytes at beginning or within zipfile
  (attempting to process anyway)
  inflating: orders.txt              
ubuntu@tryhackme:~/Desktop$ 
```

Ran `cat orders.txt`

Returned `GET Bandits C2 server: 10.10.13.37 | disable grid lockout to restore power`

Server IP is 10.10.13.37

Session completed.

## Debrief
### Win
Repairing the corrupted header made the evidence recognisable as a JPEG, unlocking the rest of the analysis.

Restoring a corrupted file signature is a core recovery skill when evidence is damaged.

Flow:
- Identified the file as unknown data with file
- Edited leading bytes in hexedit
- Re-checked the file type successfully


### Win
Binwalk exposed the embedded archive, and extracting it with the recovered password yielded the operational note.

Finding and unlocking hidden payloads is central to uncovering concealed evidence.

Flow:
- Scanned the image for embedded signatures with binwalk
- Extracted the protected archive using the password
- Read the recovered note


### Improvement
Early unzip attempts used the wrong syntax, with the password passed as a filename argument. Confirming the exact invocation before retrying would have saved time.

Flow:
- Attempted unzip with password as a bare argument
- Retried with -p and -P flags, both failing
- Extraction only succeeded once syntax matched


### Action Points
Practise EXIF field queries with JSON output
Export metadata with exiftool -j to build machine-readable timelines for future evidence. Structured metadata output speeds up correlations cross multiple artifacts.

## Lessons Learned
File signatures, magic bytes, linux commands for forensic examining like `exif`, `binwalk`, `unzip`, `strings`, `xxd`, `hexedit`

## Linked Sources
[Digital Forensics Cheatsheet, File types, hexadecimal signatures, readable markers and commands](../cheatsheets/digital-forensics.md)
