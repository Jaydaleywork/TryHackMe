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

A packet capture is called a PCAP, and stores every packet that crossed a network during a given window in time, in the exact order it arrived.


### Wireshark
Wireshark is a free tool that opens a packet capture and lays out every single packet in a list that's readable.
Packet list usually top window, packet details are bottom-left, packet bytes are bottom-right.

---

|Column	| What it tells us|
| ### | ### |
|No.	| The packet's position in the capture|
|Time	| When it was captured, relative to the start|
|Source	| The IP address that sent the packet|
|Destination	| The IP address the packet was sent to|
|Protocol	| What language the packet is speaking, for example HTTP or DNS|
|Info	| A short, human-readable summary of what the packet is doing|

---

If we wanted to know which computer a piece of traffic was sent to, the Destination column is exactly where we would look. If we wanted to know what kind of traffic we were looking at without reading a single byte of it ourselves, the Protocol column already tells us, Wireshark has done that identification work for us already.


A real capture can contain thousands of packets, almost all of it irrelevant to whatever we are investigating. Scrolling through all of them by hand would take forever, and most of what we would see has nothing to do with our case. This is where the display filter bar comes in, the text box sitting just above the packet list.

---

In Wireshark, I have filtered the PCAP by HTTP only. This shows me HTTP traffic, web requests and web responses.

'To read the whole exchange, request and response together, as readable text, we use Follow Stream.'

Right-clicked the first packet, went to Follow -> HTTP stream.

'Every request carries more than just an address to go to. It also carries a short line called the User-Agent, which identifies what program sent it. A normal browser sends something like this:

User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'

### Reading Login Details in the Packet Details Pane

'Not every login sends its password as a plain form. Some send it inside a request header called Authorization. The town portal has a small staff login page behind one of these, and it is a good place to practise reading one before we meet the real thing.'

Filtered for `http.request.uri == "/login"`

Opened up the successful sign-in:
```
Frame 28: 253 bytes on wire (2024 bits), 253 bytes captured (2024 bits)
Linux cooked capture v2
Internet Protocol Version 4, Src: 172.16.99.10, Dst: 172.16.99.60
Transmission Control Protocol, Src Port: 59684, Dst Port: 80, Seq: 1, Ack: 1, Len: 181
Hypertext Transfer Protocol
    GET /login HTTP/1.1\r\n
    Host: 172.16.99.60\r\n
    Authorization: Basic dG93bmhhbGw6Z2luZ2VyYnJlYWQ=\r\n
        Credentials: townhall:gingerbread
    User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36\r\n
    Accept: */*\r\n
    \r\n
    [Full request URI: http://172.16.99.60/login]
    [HTTP request 1/1]
    [Response in frame: 32]
```

Credentials = gingerbread



## Lessons Learned




