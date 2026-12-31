## Digital Forensics - File Types, 
### Workbook 
https://github.com/Jaydaleywork/TryHackMe/edit/main/advent-calendar-2026/day-17-unwrap-the-evidence-Digital-Forensics.md

### File Types, signature, and readable marker.

File signatures help identify **what a file actually is**, even if its name or extension has been changed. They're useful in cybersecurity when investigating unknown or suspicious files.

- **File Type:** The kind of file, such as an image (JPEG), document (PDF) or program (EXE).
- **File Extension:** The letters at the end of a filename, such as `.jpg`, `.pdf` or `.exe`.
- **File Signature (Magic Bytes):** A unique or recognisable sequence of bytes that helps identify a file's format.
- **Hex Signature:** The file signature written in hexadecimal (numbers 0-9 and letters A-F). For example, `FF D8 FF` indicates a JPEG image.
- **Readable Marker:** Recognisable text within a file's bytes, such as `PDF`, `PNG` or `MZ`.
- **Offset:** The position of a byte within a file. Offset `0` means the beginning.

**Example:** Renaming `photo.jpg` to `document.pdf` doesn't actually turn it into a PDF. Its file signature can still reveal that it's a JPEG.

**Remember:** Not every file has a unique signature. Some formats share signatures, while plain-text files (TXT) don't have a fixed one.


| File Type | Hex Signature | Readable Marker / Notes |
|---|---|---|
| JPEG (.jpg/.jpeg) | `FF D8 FF` | `JFIF` or `Exif` may follow |
| PNG (.png) | `89 50 4E 47 0D 0A 1A 0A` | `PNG` |
| GIF (.gif) | `47 49 46 38` | `GIF8`, followed by `37 61` or `39 61` |
| BMP (.bmp) | `42 4D` | `BM` |
| TIFF (.tif/.tiff) | `49 49 2A 00` / `4D 4D 00 2A` | `II` / `MM` |
| WebP (.webp) | `52 49 46 46` | `RIFF` at offset 0, `WEBP` at offset 8 |
| ICO (.ico) | `00 00 01 00` | Windows icon |
| HEIC (.heic) | Varies | Usually contains `ftypheic` or `ftypheix` |
| SVG (.svg) | Varies | XML-based; may begin with `<svg` or `<?xml` |
| PDF (.pdf) | `25 50 44 46` | `%PDF` |
| TXT (.txt) | None | Plain text; no fixed signature |
| CSV (.csv) | None | Comma-separated text; no fixed signature |
| JSON (.json) | None | Text-based; often begins with `{` or `[` |
| XML (.xml) | `3C 3F 78 6D 6C` (optional) | `<?xml`; declaration not required |
| HTML (.html/.htm) | Varies | Often `<!DOCTYPE html>` or `<html>` |
| CSS (.css) | None | Plain-text stylesheet |
| JavaScript (.js) | None | Plain-text script |
| Markdown (.md) | None | Plain text with Markdown formatting |
| YAML (.yaml/.yml) | None | Plain-text configuration |
| DOCX (.docx) | `50 4B 03 04` | ZIP container; contains `word/document.xml` |
| XLSX (.xlsx) | `50 4B 03 04` | ZIP container; contains `xl/workbook.xml` |
| PPTX (.pptx) | `50 4B 03 04` | ZIP container; contains `ppt/presentation.xml` |
| DOC (.doc) | `D0 CF 11 E0 A1 B1 1A E1` | Legacy Word OLE format |
| XLS (.xls) | `D0 CF 11 E0 A1 B1 1A E1` | Legacy Excel OLE format |
| PPT (.ppt) | `D0 CF 11 E0 A1 B1 1A E1` | Legacy PowerPoint OLE format |
| OneNote (.one) | `E4 52 5C 7B 8C D8 A7 4D` | OneNote file header |
| RTF (.rtf) | `7B 5C 72 74 66` | `{\rtf` |
| ZIP (.zip) | `50 4B 03 04` | `PK`; other ZIP signatures exist |
| 7z (.7z) | `37 7A BC AF 27 1C` | 7-Zip archive |
| RAR (.rar) | `52 61 72 21 1A 07` | `Rar!`; RAR versions differ |
| GZIP (.gz) | `1F 8B` | GZIP compressed file |
| BZIP2 (.bz2) | `42 5A 68` | `BZh` |
| XZ (.xz) | `FD 37 7A 58 5A 00` | XZ compressed file |
| TAR (.tar) | Varies | Often contains `ustar` at offset 257 |
| Windows EXE (.exe) | `4D 5A` | `MZ`; PE signature appears later |
| Windows DLL (.dll) | `4D 5A` | `MZ`; same PE container as EXE |
| Windows MSI (.msi) | `D0 CF 11 E0 A1 B1 1A E1` | OLE Compound File |
| Windows Shortcut (.lnk) | `4C 00 00 00 01 14 02 00` | Windows Shell Link header |
| Windows Registry (.reg) | Varies | Often starts with `Windows Registry Editor` |
| Windows Registry Hive | `72 65 67 66` | `regf` |
| PowerShell (.ps1) | None | Plain-text PowerShell script |
| Batch (.bat/.cmd) | None | Plain-text Windows command script |
| Python (.py) | None | Plain-text Python script |
| Shell Script (.sh) | Varies | Often starts with `#!` |
| ELF (Linux executable) | `7F 45 4C 46` | `.ELF` |
| Java Class (.class) | `CA FE BA BE` | Java bytecode |
| SQLite (.sqlite/.db) | `53 51 4C 69 74 65 20 66 6F 72 6D 61 74 20 33 00` | `SQLite format 3` |
| MP3 (.mp3) | Varies | Often `ID3` or MPEG frame-sync bytes |
| WAV (.wav) | `52 49 46 46` | `RIFF` at offset 0, `WAVE` at offset 8 |
| FLAC (.flac) | `66 4C 61 43` | `fLaC` |
| OGG (.ogg) | `4F 67 67 53` | `OggS` |
| MP4 (.mp4) | Varies | Usually `ftyp` at offset 4 |
| MOV (.mov) | Varies | QuickTime container; may contain `ftyp` |
| AVI (.avi) | `52 49 46 46` | `RIFF` at offset 0, `AVI ` at offset 8 |
| MKV (.mkv) | `1A 45 DF A3` | EBML container |
| WebM (.webm) | `1A 45 DF A3` | EBML container; WebM DocType |
| WASM (.wasm) | `00 61 73 6D` | WebAssembly binary |


### Commands
#### Linux
`file` - Used to inspect the actual contents of a file and report the file type. Disregards name.

`xxd` - Used to analyse a file in raw bytes, raw hexadecimal on the left, contents on the right.

`xxd file | head -2` - Same as above, displays the first couple of lines.

`hexedit` - Used to view and edit the individual bytes of a file, repair corrupted files. - Ctrl + X to exit, then Y to save changes. Leave without saving = Ctrl + C

`exiftool` - Reads and displays hidden metadata inside a file

`exiftool -DateTimeOriginal` - Displays exact original date and time it was taken

`exiftool -GPSPosition` - Displays exact co ordinates of picture taken, degrees, minutes and seconds. This will not be readable by most maps, but `-c` with option `%.6f` will displays co ordinates in decimal, providing co ordinates as `latitude, longitude`. Any marked West or South must begin with a `-`, so 40.689200 N, 74.044500 W becomes 40.689200, -74.044500

`exiftool filename -GPSPosition -c "%.6f"` - as above, readable as map co-ordinates

`strings` - used to scan through a file's raw bytes and print out anything that forms a readable text,  ignoring the rest. 

`unzip` - unzipped unprotected zip files.

`unzip -p` - unzip, with password, e.g. `unzip -p thepassword filename.filetype`


