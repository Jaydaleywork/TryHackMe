# Day 15 - Who Turned Out the Lights
**Link:** - https://tryhackme.com/room/networktrafficanalysis-aoc2026-f9nsphgbrg
**Difficulty:** Easy | **Date:** 2026-12-15 | **Tags:** web, privesc

## Summary
The lights are out across Wareville. From her window, McSkidy can see the whole town gone dark, every house, the Gazette, the harbour, all of it. Only one building still glows: her own SOC hall, humming along on a generator with a fuel gauge she does not want to look at too closely.

The GET Bandits cut the power. They think the dark hides them. It does not.

Just before the town went black, McSkidy's SOC did one last useful thing. It recorded. Every message that crossed the network in those final minutes got saved to a file, a packet capture, sitting on the desktop in front of her right now.

"If I can read what they sent," she says, pulling the file up on the one monitor still lit, "I can find out where they're hiding."

Taped to the side of that monitor is a coffee-stained sticky note, something she scribbled to herself during training and never got round to throwing away. http, "follow the stream", two lines that mean nothing to her yet. She almost peels it off and bins it in the recycling. Almost.

Little does she know, that grubby sticky note is exactly what she is about to need.

Our job in this room is to sit next to McSkidy and do what she is about to do: open that capture, work out how the GET Bandits switched off the town, and follow the trail back to wherever they are operating from. Everything here happens in a graphical tool called Wireshark. There is no command line, no scripting, just clicking, filtering, and reading.

## Learning Objectives
By the end of this room, we will be able to:

Explain what a packet is and what a packet capture actually contains
Open a capture in Wireshark and read the packet list
Use a display filter to cut a busy capture down to only the traffic that matters
Follow a single conversation to read exactly what was sent, including login credentials the moment Wireshark decodes them for us
Spot an attacker's signature repeated across many packets


## Notes
During computer data transfer, data is wrapped into packets. It is given a "from" and "to" address. Web pages may be too big, so they are split into hundreds of packets, each sent separately and reassembled at the other end.


All attack commands are sent as one or more packets from an attacker, thus always having a trace.


Every device on a network has an IP address, something like 10.87.45.2. Every packet will contain a source and destination IP Address.


Computers agree on a shared language, called a protocol. These could include:

| Protocol | What it is used for |
|---|---|
| HTTP | Loading web pages and talking to web-based control panels|
| DNS | Turning a name like `vaulthaxors.thm` into an IP address, the network's phone book |
| TCP | The underlying connection that carries HTTP (and much else) reliably from one end to the other |


Every packet in a capture has it's protocol tagged, Wireshark shows us the tag. If a packet is HTTP, it's almost certainly a web request or response. 
- Makes sense for a web-based control panel

A packet capture is called a PCAP, and 


## Lessons Learned




