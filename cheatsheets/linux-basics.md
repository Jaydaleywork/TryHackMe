pwd - stands for "print working directory" and it tells you exactly where you currently are in the file system. It doesn't take any real beginner-friendly flags; it's about as simple as commands get, and you'll use it constantly to stay oriented.


ls (LS) - lists the contents of a directory. On its own it just shows names 

ls -l (LS -L) - gives you a more detailed view (permissions, size, last modified date) 

ls -a (LS -A) - shows hidden files too (anything starting with a dot). You'll see both used a lot as you get more comfortable.


whoami - tells you which user you're currently logged in as, handy on any machine you didn't set up yourself. 

hostname - does the same job for the machine itself, printing the name it's been given on the network. By default on most Linux systems, a standard shell prompt will look like this: [username@hostname directory]$ but there are variations and you can also customize it.


uptime - tells you how long the system has been running since it last booted, plus how many users are logged in and how busy it is. 

uptime -p - Add -p ("pretty") for a plain-English version if the default format looks a bit cryptic.


cat - ("concatenate") prints the entire contents of a file straight to your terminal. It's the simplest way to read a short file. 

cat less - For longer ones, commands like less let you scroll, but in this case, cat does the job perfectly.


lsb_release -a - prints details about the specific Linux distribution installed, useful for quickly checking what you're working with. The -a flag just means "show all available info".


free - shows memory (RAM) usage, RAW Bytes

free -h - human-readable version of free, MB and GB

df - shows disk usage, RAW Bytes

df -h - human-readable version of DF, MB and GB


systemctl status - shows you whether a specific background service is running, and since when. If the output drops you into a scrollable view instead of returning straight to your prompt, press q to get back out. Running the command with no parameters will display the overall runtime status of the system.

cd - ("change directory") moves you into a different folder. (Apache's default web content lives under /var/www/ and that's the natural place to start looking for whatever this server is actually running - ONLY RELEVANT TO WORKBOX).


Bash scripts are files containing a series of commands like the ones you have used so far. They are denoted by the .sh extension, are coloured in green on certain terminals, and have the execute permission set.

The pipe character | is used to combine two or more commands and, in this way, the output of the first command acts as the input to the second command, and then the output from that command goes to the next command, and so on. In this case, you will pipe the output of cat as input for less so that you can scroll up or down using the arrow keys. To exit, press q.
