# Day 16 - Footprints in the Snow - SSH Brute Force
**Link:** 
**Difficulty:** Easy | **Date:** 2026-12-02 | **Tags:** web, privesc

## Summary
The town of Wareville is under attack again. The GET Bandits have found a forgotten server connected to the town's network, and they are trying to break into it. McSkidy's SOC team detected hundreds of failed login attempts coming from an unknown machine, but before they could block the attacker, the system was compromised.

Inside the server is valuable information about the attackers' next move. The only way to uncover whether the threat actor successfully logged into the environment is to investigate the login attempts, understand how attackers break into systems, and recover the credentials they used.

Your mission is to help McSkidy investigate the compromised server, understand how brute-force attacks work, and learn how defenders detect and prevent them.

## Learning Objectives
Understand what SSH is and how remote authentication works

Learn how attackers perform password brute-force attacks against SSH services

Recognise brute-force activity inside authentication logs

Understand how to defend SSH servers against password attacks

## Notes
### SSH
SSH is a protocol that allows users to securely connect to another computer over a network. System admins would use this to manage servers, update software, transfer files, and troubleshoot machines.
When someone connects through SSH, the server asks for proof of identity. This process is called authentication. The user provides credentials, usually a username and password, and the SSH server checks whether they are correct. If the credentials match, access is granted. If they do not, the login attempt is rejected.


| Step | Description |
|*** | ***|
|1. Connection | A user connects to the SSH service running on a server.|
|2. Username | The user provides the account name they want to access.|
|3. Password | The user provides a password to prove they own the account.|
|4. Verification | The SSH server checks whether the credentials are correct.|
|5. Access | A successful login creates a remote shell session.|


Connecting to an SSH Server using a password:
```
user@tryhackme:~$ ssh username@server_ip
username@server_ip password:

Welcome to Ubuntu Server

username@server:~$
```


When using SSH keys, the login process changes slightly. The SSH client uses the private key stored on the user's machine, and the server checks whether it has the matching public key configured for that account. If the key pair is valid, access is granted without asking for a password.


SSH key authentication works differently. Instead of typing a password, the user proves their identity using a pair of cryptographic keys: a private key kept secret by the user and a public key stored on the server. Because the private key cannot realistically be guessed, this method is much harder to attack.

```
user@tryhackme:~$ ssh -i id_rsa.pem username@server_ip

Welcome to Ubuntu Server

username@server:~$
```

The -i option tells the SSH client which private key file to use. In this example, id_rsa.pem is the private key that proves the user's identity. If the server has the matching public key configured, the user is logged in successfully.


| Authentication Method | Strength | Weakness | 
| *** | *** | *** |
| Password | Simple and easy to deploy | Can be guessed through brute-force attacks|
| SSH Keys | Strong cryptographic protection | Requires careful key management|

### Why Attackers Target SSH
SSH is valuable to attackers because a successful login gives them a real account on the system. Unlike some attacks that only exploit a single application, an SSH compromise can provide a remote command line where attackers can explore files, steal information, install tools, and move deeper into a network.

### Connecting to the Compromised Host
Ran `ssh analyst@10.113.170.27`
-- analyst = username, IP = server

Ran password as Analyst123!

```
Welcome to Ubuntu 24.04.1 LTS (GNU/Linux 6.8.0-1017-aws x86_64)

 * Documentation:  https://help.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/pro

 System information as of Tue Dec 29 12:07:57 UTC 2026

  System load:  0.02              Temperature:           -273.1 C
  Usage of /:   5.3% of 43.55GB   Processes:             107
  Memory usage: 7%                Users logged in:       0
  Swap usage:   0%                IPv4 address for ens5: 10.113.170.27


Expanded Security Maintenance for Applications is not enabled.

0 updates can be applied immediately.

Enable ESM Apps to receive additional future security updates.
See https://ubuntu.com/esm or run: sudo pro status


The list of available updates is more than a week old.
To check for new updates run: sudo apt update


The programs included with the Ubuntu system are free software;
the exact distribution terms for each program are described in the
individual files in /usr/share/doc/*/copyright.

Ubuntu comes with ABSOLUTELY NO WARRANTY, to the extent permitted by
applicable law.

To run a command as administrator (user "root"), use "sudo <command>".
See "man sudo_root" for details.
```
Ran `id` 
Returned `uid=1002(analyst) gid=1002(analyst) groups=1002(analyst),4(adm),27(sudo)`


During an SSH brute-force attack, the attacker needs three main pieces of information:

- The target server: The IP address or hostname running the SSH service
- The username: The account they want to access
- A list of possible passwords: A collection of common or stolen passwords to test


|Step | Description|
| *** | *** |
| 1. Find SSH	| The attacker discovers a server with SSH exposed.|
| 2. Choose a username	| The attacker identifies a possible account to target.|
| 3. Try passwords	| Automated tools test many password combinations.|
| 4. Find a match	| A successful password provides access to the account.|


Manual password guessing takes far too long:
```
attacker@machine:~$ ssh admin@10.10.10.10
admin@10.10.10.10's password:

Permission denied, please try again.
```

### Automating the Attack with Hydra
Hydra if a fast login cracker tool that supports SSH, FTP, HTTP.

Used by security professionals during authorised pen testing to identify weak passwords before attackers find them.

Basic syntax for testing SSH credentials with Hydra:
```
hydra -l username -P passwords.txt ssh://server_ip
```

A simulated attack would look like:
```
attacker@machine:~$ hydra -l it-backup -P wordlist.txt ssh://10.81.116.39

Hydra v9.5 (c) 2023 by van Hauser/THC & David Maciejak - Please do not use in military or secret service organizations, or for illegal purposes (this is non-binding, these *** ignore laws and ethics anyway).

Hydra (https://github.com/vanhauser-thc/thc-hydra) starting at 2026-07-27 12:22:00
[DATA] max 16 tasks per 1 server, overall 16 tasks, 99 login tries (l:1/p:99), ~7 tries per task
[DATA] attacking ssh://10.81.116.39:22/
[22][ssh] host: 10.81.116.39   login: it-backup   password: Password321!
1 of 1 target successfully completed, 1 valid password found
```

Credentials were found - login: it-backup   password: Password321!


### Why Brute-Force Attacks Succeed
A brute-force attack does not rely on breaking encryption or bypassing SSH security. It succeeds when the account protection is weak enough for repeated guesses to eventually reveal the correct password.

The success of this attack depends on several factors:

Password strength: Short and common passwords are much easier to guess

Password reuse: A leaked password from another service may also work on SSH

Available information: Knowing usernames or organisation details helps attackers narrow their guesses

Automation: Tools like Hydra can perform thousands of login attempts much faster than a human



System records login attempts to a Linux server through SSH, these records are called authentication logs. They contain information about successful logins, failed password attempts, invalid usernames, and other events related to user authentication.

On Linux systems, these are stored at `/var/log/auth.log`

Example looks like:
```
user@server:~$ cat /var/log/auth.log

2026-07-27T10:22:04 corp-srv sshd[2190]: Failed password for it-backup from 10.10.130.54 port 59811 ssh2
2026-07-27T10:22:04 corp-srv sshd[2198]: Failed password for it-backup from 10.10.130.54 port 59809 ssh2
2026-07-27T10:22:05 corp-srv sshd[2330]: Failed password for invalid user it-admin from 10.10.130.54 port 59854 ssh2
2026-07-27T10:22:06 corp-srv sshd[2190]: Accepted password for it-backup from 10.10.130.54 port 59811 ssh2
```

| Log Entry	| Meaning | 
| *** | *** |
| Failed password	| A login attempt was made, but the password was incorrect. |
| invalid user	| The username does not exist on the system. |
| Accepted password	| A successful password login occurred. |


### Spotting Brute-Force Behaviour
A single failed login is not unusual. Users forget passwords, mistype usernames, or accidentally enter incorrect credentials. The warning sign is when hundreds of failed attempts appear close together.

During a brute-force attack, defenders usually notice patterns such as:

The same IP address making many login attempts

Repeated attempts against the same username

Attempts against many different usernames

A successful login after many failures

Example:
```
Failed password for admin from 10.10.10.50 port 42100 ssh2
Failed password for admin from 10.10.10.50 port 42101 ssh2
Failed password for admin from 10.10.10.50 port 42102 ssh2
Failed password for backup from 10.10.10.50 port 42103 ssh2
Accepted password for backup from 10.10.10.50 port 42104 ssh2
```

### Filtering Logs Efficiently
Real authentication logs can contain thousands of lines. Instead of reading everything manually, investigators use command-line tools to search for useful information.

The grep command searches through text and displays only lines matching a specific keyword. For example, we can search for failed SSH attempts:


Searching for Failed Logins:
```
user@server:~$ grep "Failed password" /var/log/auth.log

Failed password for invalid user admin from 10.10.10.50 port 43210 ssh2
Failed password for invalid user admin from 10.10.10.50 port 43211 ssh2
```

Searching for Successful Logins:
```
user@server:~$ grep "Accepted password" /var/log/auth.log

Accepted password for backup from 10.10.10.50 port 43215 ssh2
```

### Exploring the case file
Still signed in, ran `cat /var/log/auth.log.1`

Massive dump of text

ran `grep "Failed Password" /var/log/auth.log.1`

A lot of failed attempts from 192.168.130.54, on numerous different ports, ssh2.

Different user accounts attempted, it-backup, it-admin and it-support, it-support had accepted passwords. Backup and admin were failed accounts.

```
analyst@cort-srv:~$ grep "Accepted password" /var/log/auth.log.1
2026-07-28T10:27:29.630578+00:00 cort-srv sshd[2036]: Accepted password for it-support from 192.168.130.54 port 50260 ssh2
2026-07-28T10:34:00.742491+00:00 cort-srv sshd[2355]: Accepted password for it-support from 192.168.130.54 port 50600 ssh2
```

## Debrief
### Win
Filtering the rotated authentication log for failed and accepted password entries surfaced the brute-force pattern and the first successful login.

Correlating failures with a later success is how analysts confirm a password compromise.

Flow:

- Searched rotated log for failed password entries
- 
- Searched rotated log for accepted password entries

### Improvement
Several attempts failed from a directory change into a file, a capitalised command typo, and a missing leading slash in the path. Each cost a round trip.

Precise paths and command names prevent wasted time during log triage and keep investigations reproducible.

Flow:
- Attempted cd into a log file
- Typed Grep instead of grep
- Omitted the leading slash in the path

### Action Points
Filter logs in one pass with grep -E
Chain grep -E "Failed password|Accepted password" to see failure streaks and the following success together for faster correlation.

## Lessons Learned

Use 'grep' to filter key phrases, such as "Failed password", "Accepted password".
'cat' is used to visit files.
'grep -E' used to chain commands together for easier viewing, can see accepted and failed passwords in one go
Authentication logs are usually stored at /var/log/auth.log
Keys are much harder to crack than just passwords, which can be brute forced
Hydra is a brute-forcing password tool.
