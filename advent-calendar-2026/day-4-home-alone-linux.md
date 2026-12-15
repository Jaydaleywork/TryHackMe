# Day 4 - /home Alone - Linux

**Link:** https://tryhackme.com/room/linuxcli-aoc2026-h0bct7wopg  
**Difficulty:** Easy | **Date:** 2026-09-12 | **Tags:** web, privesc
**Cheat sheet:** [Linux basics](../cheatsheets/linux-basics.md)

---

## Summary

With Wareville deserted, McSkidy has spent the last few hours doing the least glamorous job in cybersecurity: an inventory. If she's going to defend this town alone, she needs to know exactly what's plugged in, what's running, and what can be weaponized. One machine at a time, she's been walking the Wareville Data Centre, cataloguing everything into her SOC inventory.

Most of it was exactly what she'd expect. But then she spots something tucked in the back corner: an old test machine, dusty, quiet, clearly not touched in a long time. She still has the login for it, from... whenever this was. She can't quite remember.

---

## Learning Objectives

- Move around a Linux file system
- Read the contents of a file from the terminal
- Check basic system information
- Investigate a running service

---

## Notes

**Machine:** `mcskidy@ECTO1-WEB`

### 1. Working directory

```console
mcskidy@ECTO1-WEB:~$ pwd
/home/mcskidy
```

Entered `pwd`; current directory is `/home/mcskidy`.

### 2. Listing files

```console
mcskidy@ECTO1-WEB:~$ ls -l
total 4
-rw-rw-r-- 1 mcskidy mcskidy 592 Jul 23 14:59 notes.txt
mcskidy@ECTO1-WEB:~$
```

Entered `ls -l` to list files in the home directory. A text file is present.

### 3. Identifying user and host

```console
mcskidy@ECTO1-WEB:~$ whoami
mcskidy
mcskidy@ECTO1-WEB:~$ hostname
ECTO1-WEB
mcskidy@ECTO1-WEB:~$
```

Some due diligence to identify the user and hostname.

### 4. Checking uptime

```console
mcskidy@ECTO1-WEB:~$ uptime
 12:17:43 up 401 days, 16:10, 1 user, load average: 0.17 0.28 0.19
```

Checked uptime on the device.

### 5. Reading the notes file

```text
mcskidy@ECTO1-WEB:~$ cat notes.txt
2025-11-02 23:07
starting development
TODO: think of a name
2025-11-09 21:47
things are not great, branching is horrible
might need to use regex
thought of calling it ELIZA but could be misleading
TECHNO does not sound right either
TODO: find a proper name
2025-11-15 01:17
it does something, not sure what
answers are all over the place
named it ECTO1 in the end, it sounds nice
TODO: polish the interface
2025-11-16 16:40
milk
potatoes
eggs
candy
TODO: use a real grocery list app
2025-11-30 11:56
leaving everything running before the holidays
hope nothing breaks
TODO: add guardrails
mcskidy@ECTO1-WEB:~$
```

Used `cat notes.txt` to read the file.

### 6. Linux distribution

```console
mcskidy@ECTO1-WEB:~$ lsb_release -a
No LSB modules are available.
Distributor ID: Ubuntu
Description: Ubuntu 24.04.4 LTS
Release: 24.04
Codename: noble
mcskidy@ECTO1-WEB:~$
```

Used `lsb_release -a` to find information about the current Linux distribution.

### 7. RAM and disk usage

```console
mcskidy@ECTO1-WEB:~$ free
 total used free shared buff/cache available
Mem: 446112 290140 47288 1196 145168 155972
Swap: 0 0 0
mcskidy@ECTO1-WEB:~$ free -h
 total used free shared buff/cache available
Mem: 435Mi 283Mi 46Mi 1.2Mi 141Mi 152Mi
Swap: 0B 0B 0B
mcskidy@ECTO1-WEB:~$ df
Filesystem 1K-blocks Used Available Use% Mounted on
/dev/root 20252352 17698848 2537120 88% /
tmpfs 223056 0 223056 0% /dev/shm
tmpfs 89224 844 88380 1% /run
tmpfs 5120 0 5120 0% /run/lock
tmpfs 44608 12 44596 1% /run/user/1001
mcskidy@ECTO1-WEB:~$ df -h
Filesystem Size Used Avail Use% Mounted on
/dev/root 20G 17G 2.5G 88% /
tmpfs 218M 0 218M 0% /dev/shm
tmpfs 88M 844K 87M 1% /run
tmpfs 5.0M 0 5.0M 0% /run/lock
tmpfs 44M 12K 44M 1% /run/user/1001
mcskidy@ECTO1-WEB:~$
```

Checked RAM and disk usage with `free` (RAM) and `df` (disk). The `-h` flag makes the output human-readable.

### 8. System services

Additional terminal text noted: `Try: sudo apt install <deb name>`.

```text
mcskidy@ECTO1-WEB:~$ systemctl status
● ECTO1-WEB
 State: running
 Units: 420 loaded (incl. loaded aliases)
 Jobs: 0 queued
 Failed: 0 units
 Since: Sun 2025-11-02 20:07:44 UTC; 401 days ago
 systemd: 255.4-1ubuntu8.16
 CGroup: /
 ├─init.scope
 │ └─1 /sbin/init
 └─system.slice
 ├─acpid.service
 │ └─580 /usr/sbin/acpid
 ├─apache2.service
 │ ├─680 /usr/sbin/apache2 -k start
 │ ├─683 /usr/sbin/apache2 -k start
 │ ├─685 /usr/sbin/apache2 -k start
 │ └─686 /usr/sbin/apache2 -k start
 ├─badr.service
 │ └─1258 /etc/badr/badr --config /etc/badr/rules.yaml --config /etc/badr/room.c
onfig.yaml --config /etc/badr/labels.yaml ">" /var/log/badr.log "2>&1"
 ├─cron.service
 │ └─584 /usr/sbin/cron -f -P
 ├─dbus.service
 │ └─585 @dbus-daemon --system --address=systemd: --nofork --nopidfile --systemd
-activation --syslog-only
 ├─multipathd.service
 │ └─174 /sbin/multipathd -d -s
 ├─polkit.service
 │ └─750 /usr/lib/polkit-1/polkitd --no-debug
 ├─rsyslog.service
 │ └─669 /usr/sbin/rsyslogd -n -iNONE
 ├─snap.amazon-ssm-agent.amazon-ssm-agent.service
 │ ├─596 /snap/amazon-ssm-agent/13349/amazon-ssm-agent
 │ └─1056 /snap/amazon-ssm-agent/13349/ssm-agent-worker
 ├─snapd.service
 │ └─600 /usr/lib/snapd/snapd
 └─ssh.service
 └─1109 "sshd: /usr/sbin/sshd -D -o AuthorizedKeysCommand /usr/share/ec2-insta
nce-connect/eic_run_authorized_keys %u %f -o AuthorizedKeysCommandUser ec2-instance-connect
[listener] 0 of 10-100 startups"
 ├─system-getty.slice
 │ └─getty@tty1.service
 │ └─642 /sbin/agetty -o "-p -- \\u" --noclear - linux
mcskidy@ECTO1-WEB:~$
```

Checked background services and their running state. Press `q` to exit the pager. Apache web server is running. Some long lines above were wrapped in the original terminal capture.

### 9. Investigating the web server directory

```console
mcskidy@ECTO1-WEB:~$ cd /var/www/
mcskidy@ECTO1-WEB:/var/www$ ls -l
total 8
drwxr-xr-x 2 root root 4096 Jul 24 09:16 ecto1
drwxr-xr-x 2 root root 4096 Jul 24 07:53 html
mcskidy@ECTO1-WEB:/var/www$ cd ecto1
mcskidy@ECTO1-WEB:/var/www/ecto1$ ls -l
total 12
-rwxr-xr-x 1 root root 2979 Jul 24 09:10 call-ecto1.sh
-rw-r--r-- 1 root root 4046 Jul 24 07:56 index.html
-rw-r--r-- 1 root root 251 Jul 24 08:54 quotes.txt
mcskidy@ECTO1-WEB:/var/www/ecto1$
```

Investigating the web server files.

### 10. Reviewing the script

```bash
mcskidy@ECTO1-WEB:/var/www/ecto1$ cat call-ecto1.sh | less
#!/bin/bash
call-ecto1.sh - dual CLI/CGI script.
QUOTES_FILE="/var/www/ecto1/quotes.txt"
urldecode() {
 local data="${1//+/ }"
 printf '%b' "${data//%/\\x}"
}
random_quote() {
 local quotes=()
 while IFS= read -r line; do
 [ -n "$line" ] && quotes+=("$line")
 done < "$QUOTES_FILE"
 local count=${#quotes[@]}
 if [ "$count" -gt 0 ]; then
 echo "${quotes[$((RANDOM % count))]}"
 else
 echo "Hello there."
 fi
}
reply() {
 local input="$1"
 local input_lc="${input,,}"
 # Prio 1. Flag trigger
 if [[ "$input_lc" =~ (secret|code|password|christmas|xmas|santa|holiday|winter) ]]; then
 echo "Glad you asked, I have something for you: THM{m3rry_chr1stm4s_mcsk1dy}"
 return
 fi
 # Prio 2. SW quotes
 if [[ "$input_lc" =~ (general|kenobi|star wars) ]]; then
 random_quote
 return
 fi
 # Prio 3. Old names callback
 if [[ "$input_lc" =~ (eliza|techno) ]]; then
 echo "That name sounds familiar."
 return
 fi
}
```

Investigated the script. Found the key: `THM{m3rry_chr1stm4s_mcsk1dy}`. The captured excerpt may not represent the complete script.

---

## Debrief

### Source review

Opened the web application script in a scrollable pager to review application logic for embedded secrets. A pager helps avoid missing lines that scroll off screen.

**Flow:**
- Navigated to `/var/www/ecto1`.
- Listed files to identify `call-ecto1.sh`.
- Opened the script in `less`.

### Service investigation

Checked overall systemd status to establish a baseline before focusing on the web server. Starting with system-wide service state helps prioritise further investigation.

**Flow:**
- Reviewed overall systemd status.
- Narrowed focus towards the web service.

### Command entry and navigation

Two typos (`1s` instead of `ls`, and `systemct1` instead of `systemctl`) produced errors before the correct commands ran. Careful typing helps avoid wasted time and confusion.

**Flow:**
- Typed `1s` instead of `ls`.
- Typed `systemct1` instead of `systemctl`.
- Retyped the correct commands.

**Tip:** Use `less +/THM{ call-ecto1.sh` to open the file and jump towards the matching text.

---

## Lessons Learned

**`pwd`**  
Print working directory. Shows your current location in the filesystem. A simple command used constantly to stay oriented.

**`ls`**  
Lists directory contents. `ls -l` shows details such as permissions, size and modification date; `ls -a` also shows hidden files (names starting with a dot).

**`whoami` and `hostname`**  
`whoami` shows the current user, while `hostname` shows the machine name. Shell prompts often include a username, hostname and directory, although their format varies.

**`uptime`**  
Shows how long the system has been running, logged-in users and load averages. `uptime -p` gives a simpler, human-readable duration.

**`cat`**  
Prints file contents in the terminal. Useful for short files; `less` is easier for longer files because you can scroll.

**`lsb_release -a`**  
Shows information about the installed Linux distribution. `-a` requests all available details.

**`free` and `df`**  
`free` shows memory usage and `df` shows filesystem disk usage. Add `-h` for human-readable units.

**`systemctl status`**  
Shows systemd runtime status. `systemctl status <service>` focuses on a particular service. Press `q` to leave a pager if one opens.

**`cd`**  
Changes directory. `/var/www/` is a common location for Apache web content on Ubuntu.

**Bash scripts (`.sh`)**  
Files containing shell commands. The `.sh` suffix is conventional; execution depends on permissions and how the script is invoked.

**Pipe (`|`)**  
Passes the output of one command into another. For example, `cat call-ecto1.sh | less` opens file content in a scrollable pager; press `q` to exit.

## Linked Sources
Cheatsheet [Useful Linux Commands](../cheatsheets/linux-basics.md)
