# Linux Command Cheat Sheet
**Advent room:** [Day 4 - /home Alone](../advent-calendar-2026/day-4-home-alone-linux.md)

A quick reference for basic Linux commands and concepts.

---

## Navigation and Files

*`pwd`*  
**What it does:** Stands for "print working directory" and shows your current location in the filesystem.  
**When to use it:** To check which directory you're working in.

*`ls`*  
**What it does:** Lists the contents of a directory.  
**When to use it:** To see the files and folders available.

*`ls -l`*  
**What it does:** Shows a detailed listing, including permissions, ownership, size and modification time.  
**When to use it:** To inspect file details.

*`ls -a`*  
**What it does:** Includes hidden files and directories, whose names usually start with a dot.  
**When to use it:** To find configuration files that don't appear in a normal listing.

*`cat`*  
**What it does:** Prints file contents to the terminal.  
**When to use it:** To read short text files, for example `cat notes.txt`.

*`less`*  
**What it does:** Opens text in a scrollable pager.  
**When to use it:** To read longer files, for example `less notes.txt`. Press `q` to exit.

*`cd`*  
**What it does:** Stands for "change directory" and moves you to another directory.  
**When to use it:** To navigate the filesystem, for example `cd /var/www/`. The `/var/www/` path is relevant to many Apache web-server setups, including the TryHackMe machine, but not every Linux system.

---

## User and System Information

*`whoami`*  
**What it does:** Displays the current effective username.  
**When to use it:** To check which account your shell is running as.

*`hostname`*  
**What it does:** Prints the machine's hostname.  
**When to use it:** To identify the system you're connected to.

**Shell prompt example:** `username@hostname:~$`  
Prompts vary by Linux distribution and configuration.

*`uptime`*  
**What it does:** Shows how long the system has been running, logged-in user count and load averages.  
**When to use it:** To get a quick view of system uptime and load.

*`uptime -p`*  
**What it does:** Shows uptime in a more readable format.  
**When to use it:** When you just need to know how long the machine has been running.

*`lsb_release -a`*  
**What it does:** Displays Linux distribution information, if the `lsb_release` utility is installed.  
**When to use it:** To identify the distribution and release version.

---

## Memory and Disk Usage

*`free`*  
**What it does:** Shows RAM and swap usage, usually in kibibytes by default.  
**When to use it:** To check available memory.

*`free -h`*  
**What it does:** Displays memory figures in human-readable units such as MiB and GiB.  
**When to use it:** To make memory usage easier to interpret.

*`df`*  
**What it does:** Reports filesystem disk-space usage, normally in 1K blocks by default.  
**When to use it:** To check used and available filesystem space.

*`df -h`*  
**What it does:** Displays filesystem sizes in human-readable units.  
**When to use it:** To quickly check whether a disk is running low on space.

---

## Services and Processes

*`systemctl status`*  
**What it does:** Shows an overview of the systemd manager's status.  
**When to use it:** To inspect the overall state of services on a system using systemd.

*`systemctl status apache2`*  
**What it does:** Shows the status of the named service, including whether it is active and recent log messages.  
**When to use it:** To investigate a particular service. Replace `apache2` with the relevant service name. Press `q` to exit the pager if one opens.

---

## Shell Scripting and Pipes

*Bash scripts (`.sh`)*  
**What they are:** Text files containing shell commands. The `.sh` extension is a naming convention, not a requirement.  
**When to use them:** To automate repeated command-line tasks. Execution depends on how the script is invoked and its permissions.

*Pipe (`|`)*  
**What it does:** Sends the output of one command into the input of another.  
**When to use it:** To combine commands, such as viewing long output in a pager.

**Example:**

```bash
cat notes.txt | less
```

This sends the output of `cat` into `less`, allowing you to scroll through it. Press `q` to exit. You can also simply use `less notes.txt`.
