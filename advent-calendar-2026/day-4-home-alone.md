# Day 4 /home Alone
**Link:** https://tryhackme.com/room/linuxcli-aoc2026-h0bct7wopg
**Difficulty:** Easy | **Date:** 2026-09-12 | **Tags:** web, privesc

## Summary
With Wareville deserted, McSkidy has spent the last few hours doing the least glamorous job in cybersecurity: an inventory. If she's going to defend this town alone, she needs to know exactly what's plugged in, what's running, and what can be weaponized. One machine at a time, she's been walking the Wareville Data Centre, cataloguing everything into her SOC inventory.

Most of it was exactly what she'd expect. But then she spots something tucked in the back corner: an old test machine, dusty, quiet, clearly not touched in a long time. She still has the login for it, from... whenever this was. She can't quite remember.

## Learning Objectives
Move around a Linux file system
Read the contents of a file from the terminal
Check basic system information
Investigate a running service

## Notes
Machine name mcskidy@ECTO1-WEB

mcskidy@ECTO1-WEB:~$ pwd
/home/mcskidy
- Entered pwd, I am in /home/mcskidy



mcskidy@ECTO1-WEB:~$ ls -l
total 4
-rw-rw-r-- 1 mcskidy mcskidy 592 Jul 23 14:59 notes.txt
mcskidy@ECTO1-WEB:~$ 
- Entered ls -l, list of files in home directory. Seems a text file is present.



mcskidy@ECTO1-WEB:~$ whoami
mcskidy
mcskidy@ECTO1-WEB:~$ hostname
ECTO1-WEB
mcskidy@ECTO1-WEB:~$ 
- Some due diligence, identify user and host name



mcskidy@ECTO1-WEB:~$ uptime
 12:17:43 up 401 days, 16:10, 1 user, load average: 0.17 0.28 0.19
- Checked uptime on device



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
- used cat notes.txt to read file



mcskidy@ECTO1-WEB:~$ lsb_release -a
No LSB modules are available.
Distributor ID: Ubuntu
Description:    Ubuntu 24.04.4 LTS
Release:        24.04
Codename:       noble
mcskidy@ECTO1-WEB:~$ 
- Used lsb_release -a to find information about current Linux distribution



mcskidy@ECTO1-WEB:~$ free 
               total        used        free      shared  buff/cache   available
Mem:          446112      290140       47288        1196      145168      155972
Swap:              0           0           0
mcskidy@ECTO1-WEB:~$ free -h
               total        used        free      shared  buff/cache   available
Mem:           435Mi       283Mi        46Mi       1.2Mi       141Mi       152Mi
Swap:             0B          0B          0B
mcskidy@ECTO1-WEB:~$ df
Filesystem     1K-blocks     Used Available Use% Mounted on
/dev/root       20252352 17698848   2537120  88% /
tmpfs             223056        0    223056   0% /dev/shm
tmpfs              89224      844     88380   1% /run
tmpfs               5120        0      5120   0% /run/lock
tmpfs              44608       12     44596   1% /run/user/1001
mcskidy@ECTO1-WEB:~$ df -h
Filesystem      Size  Used Avail Use% Mounted on
/dev/root        20G   17G  2.5G  88% /
tmpfs           218M     0  218M   0% /dev/shm
tmpfs            88M  844K   87M   1% /run
tmpfs           5.0M     0  5.0M   0% /run/lock
tmpfs            44M   12K   44M   1% /run/user/1001
mcskidy@ECTO1-WEB:~$ 
- Checked RAM and disk usage with -h human readable task, df (disk space) and free (RAM usage)



Try: sudo apt install <deb name>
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
              │   └─642 /sbin/agetty -o "-p -- \\u" --noclear - linux
mcskidy@ECTO1-WEB:~$
- Checking background services and since when, q to back out. Web server is running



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
-rw-r--r-- 1 root root  251 Jul 24 08:54 quotes.txt
mcskidy@ECTO1-WEB:/var/www/ecto1$ 
- Investigating web server



mcskidy@ECTO1-WEB:/var/www/ecto1$ cat call-ecto1.sh | less
#!/bin/bash
# call-ecto1.sh - dual CLI/CGI script.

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
- Investigating scrip, key THM{m3rry_chr1stm4s_mcsk1dy}


## Recon
## Enumeration
## Exploitation / Foothold
## Privilege Escalation
## Key Commands

## Debrief
You opened the web application script in a scrollable pager, enabling careful review of the application logic for embedded secrets.

Reviewing source with a pager avoids missing lines that scroll off screen during on-host triage.

Flow:
- Navigated to /var/www/ecto1
- Listed files to identify call-ecto1.sh
- Opened script in less for review

You checked overall systemd status, establishing a baseline of services before drilling into the web server.

Starting from system-wide service state helps prioritize which services warrant deeper investigation.

Flow:
- Reviewed overall systemd status
- Narrowed focus toward web service

Two typos (1s for ls, systemct1 for systemctl) produced errors before correct commands ran. Careful typing prevents wasted time during triage.

Clean command entry keeps investigations fast and avoids misreading error output as real findings.

Flow:
- Typed 1s instead of ls
- Typed systemct1 instead of systemctl
- Retyped correct commands afterward

- Use less search to jump to key lines
  Open directly to a search with less +/THM{ call-ecto1.sh to jump straight to the relevant section.

## Lessons Learned
Theory: pwd stands for "print working directory" and it tells you exactly where you currently are in the file system. It doesn't take any real beginner-friendly flags; it's about as simple as commands get, and you'll use it constantly to stay oriented.

Theory: ls lists the contents of a directory. On its own it just shows names, but ls -l gives you a more detailed view (permissions, size, last modified date), and ls -a shows hidden files too (anything starting with a dot). You'll see both used a lot as you get more comfortable.

Theory: whoami tells you which user you're currently logged in as, handy on any machine you didn't set up yourself. hostname does the same job for the machine itself, printing the name it's been given on the network. By default on most Linux systems, a standard shell prompt will look like this: [username@hostname directory]$ but there are variations and you can also customize it.

Theory: uptime tells you how long the system has been running since it last booted, plus how many users are logged in and how busy it is. Add -p ("pretty") for a plain-English version if the default format looks a bit cryptic.

Theory: cat ("concatenate") prints the entire contents of a file straight to your terminal. It's the simplest way to read a short file. For longer ones, commands like less let you scroll, but in this case, cat does the job perfectly.

Theory: lsb_release -a prints details about the specific Linux distribution installed, useful for quickly checking what you're working with. The -a flag just means "show all available info".

Theory: free shows memory (RAM) usage, and df shows disk usage. Both default to raw byte counts, which are hard to read at a glance. Add -h ("human-readable") to either one and you'll get friendly units like MB and GB instead.

Theory: systemctl status <service> shows you whether a specific background service is running, and since when. If the output drops you into a scrollable view instead of returning straight to your prompt, press q to get back out. Running the command with no parameters will display the overall runtime status of the system.

Theory: cd ("change directory") moves you into a different folder. Apache's default web content lives under /var/www/ and that's the natural place to start looking for whatever this server is actually running.

Theory: Bash scripts are files containing a series of commands like the ones you have used so far. They are denoted by the .sh extension, are coloured in green on certain terminals, and have the execute permission set.

Theory: The pipe character | is used to combine two or more commands and, in this way, the output of the first command acts as the input to the second command, and then the output from that command goes to the next command, and so on. In this case, you will pipe the output of cat as input for less so that you can scroll up or down using the arrow keys. To exit, press q.
