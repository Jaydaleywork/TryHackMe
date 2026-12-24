# Wireshark Cheatsheet
Advent Room: [Day 15 - Who Turned Out the Lights](../advent-calendar-2026/day-15-who-turned-out-the-lights-network-traffic-analysis.md)

Wireshark is a network packet analyser used to investigate network traffic, troubleshoot connections, and identify activity during cybersecurity incidents.

**Remember:**
- **Packet Capture:** A collection of recorded network packets.
- **Display Filter:** Shows matching packets without deleting others.
- **Follow Stream:** Reconstructs a conversation between endpoints.
- **Important:** Network traffic provides evidence of activity, but doesn't always prove what happened inside an application.

---

## 1. Basic Protocol Filters

### `http`
- **Does:** Shows recognised HTTP traffic.
- **Find:** Web requests, responses, URLs, methods, and headers.

### `dns`
- **Does:** Shows recognised DNS traffic.
- **Find:** Domain lookups, queried domains, and returned IP addresses.

### `tcp`
- **Does:** Shows TCP packets.
- **Find:** Connection attempts, established connections, resets, and retransmissions.

### `udp`
- **Does:** Shows UDP packets.
- **Find:** Connectionless traffic, including DNS and other UDP-based services.

### `ip`
- **Does:** Shows IPv4 packets.
- **Find:** Source and destination IPv4 addresses.

### `ipv6`
- **Does:** Shows IPv6 packets.
- **Find:** Source and destination IPv6 addresses.

### `tls`
- **Does:** Shows recognised TLS traffic.
- **Find:** TLS handshakes, certificates where available, and encrypted communication metadata.

### `arp`
- **Does:** Shows Address Resolution Protocol traffic.
- **Find:** Devices requesting or advertising local IPv4-to-MAC address mappings.

### `icmp`
- **Does:** Shows ICMPv4 packets.
- **Find:** Ping requests, replies, and network error messages.

---

## 2. HTTP Filters

Useful for investigating web activity, suspicious requests, and possible attacker actions.

### `http.request`
- **Does:** Shows HTTP requests only.
- **Find:** Client actions, requested resources, HTTP methods, and headers.

### `http.response`
- **Does:** Shows HTTP responses only.
- **Find:** Server replies, status codes, and returned content.

### `http.request.method == "POST"`
- **Does:** Shows HTTP POST requests.
- **Find:** Form submissions, API requests, and potentially submitted data.

### `http.request.method == "GET"`
- **Does:** Shows HTTP GET requests.
- **Find:** Requested webpages, resources, and URL parameters.

### `http.request.uri == "/login"`
- **Does:** Shows requests matching that exact URI.
- **Find:** Requests specifically targeting `/login`.

### `http.request.uri contains "admin"`
- **Does:** Shows requests with `admin` anywhere in the URI.
- **Find:** Requests involving admin-related paths or parameters.

### `http.request.uri contains "checkin"`
- **Does:** Shows requests containing `checkin` in the URI.
- **Find:** Check-in endpoints and related requests.

### `http.response.code == 200`
- **Does:** Shows HTTP 200 responses.
- **Find:** Requests the server reports as successful at the HTTP level.

### `http.response.code == 401`
- **Does:** Shows HTTP 401 responses.
- **Find:** Requests requiring valid authentication, potentially failed login attempts.

### `http.response.code == 403`
- **Does:** Shows HTTP 403 responses.
- **Find:** Requests the server refused to authorise.

### `http.response.code == 404`
- **Does:** Shows HTTP 404 responses.
- **Find:** Missing resources and potentially suspicious endpoint probing.

### `http.user_agent`
- **Does:** Shows HTTP packets containing a User-Agent field.
- **Find:** Reported browsers, scripts, tools, and automated clients.

### `http.user_agent contains "python"`
- **Does:** Shows User-Agent values containing `python`.
- **Find:** Requests potentially made using Python-based HTTP clients.

### `http.authorization`
- **Does:** Shows HTTP packets containing an Authorization field.
- **Find:** Authentication schemes and potentially exposed credentials or tokens.

### `http.cookie`
- **Does:** Shows HTTP packets containing a Cookie field.
- **Find:** Session identifiers and other client-supplied cookies.

---

## 3. IP Address and Port Filters

Useful for tracking traffic between devices.

### `ip.addr == 192.0.2.10`
- **Does:** Shows IPv4 packets involving this address.
- **Find:** Incoming and outgoing traffic associated with the device.

### `ip.src == 192.0.2.10`
- **Does:** Shows IPv4 packets originating from this address.
- **Find:** Connections and traffic sent by the device.

### `ip.dst == 192.0.2.10`
- **Does:** Shows IPv4 packets destined for this address.
- **Find:** Traffic targeting the device.

### `tcp.port == 80`
- **Does:** Shows TCP packets using port 80.
- **Find:** Traffic on the conventional HTTP port, whether or not it decodes as HTTP.

### `tcp.port == 443`
- **Does:** Shows TCP packets using port 443.
- **Find:** Traffic on the conventional HTTPS port, usually encrypted.

### `tcp.stream == 0`
- **Does:** Shows packets belonging to TCP stream 0.
- **Find:** The first indexed TCP conversation in the capture.

**Tip:** Replace example addresses, ports, and stream numbers with values from your investigation.

---

## 4. Combining Filters

Combine conditions to investigate specific activity.

### `http && ip.addr == 192.0.2.10`
- **Does:** Shows recognised HTTP traffic involving this IPv4 address.
- **Find:** HTTP activity associated with a particular device.

### `http.request && http.request.method == "POST"`
- **Does:** Shows HTTP POST requests only.
- **Find:** Potential submissions, uploads, or API actions.

### `http.request.uri contains "admin" && http.request.method == "POST"`
- **Does:** Shows POST requests containing `admin` in the URI.
- **Find:** Potentially sensitive administrative requests.

### `ip.src == 192.0.2.10 && tcp.dstport == 80`
- **Does:** Shows TCP traffic sent from this IP to destination port 80.
- **Find:** Connections initiated towards services using TCP port 80.

### `http.response.code == 401 || http.response.code == 403`
- **Does:** Shows HTTP 401 or 403 responses.
- **Find:** Authentication challenges and refused requests.

### `http.request && !(http.request.method == "GET")`
- **Does:** Shows HTTP requests excluding GET requests.
- **Find:** POST, PUT, DELETE, and other HTTP methods.

**Operators:**
- `&&` = AND (both conditions)
- `||` = OR (either condition)
- `!` = NOT (exclude condition)
- `==` = Exact equality
- `contains` = Contains specified text

---

## 5. Other Useful Protocols

### `ftp`
- **Does:** Shows recognised FTP traffic.
- **Find:** File-transfer commands, usernames, and potentially exposed passwords.

### `smtp`
- **Does:** Shows recognised SMTP traffic.
- **Find:** Email transfer commands and potentially readable message data.

### `dhcp`
- **Does:** Shows DHCP traffic recognised by the relevant dissector.
- **Find:** IP address requests, offers, and assignments.

### `smb`
- **Does:** Shows recognised SMB traffic.
- **Find:** Windows file-sharing activity, share access, and file operations.

### `ssh`
- **Does:** Shows recognised SSH traffic.
- **Find:** SSH connections and handshake metadata, not normally readable commands.

### `quic`
- **Does:** Shows recognised QUIC traffic.
- **Find:** QUIC connection metadata, usually without readable application content.

**Remember:** Encrypted traffic can conceal application data, and protocol filters depend on Wireshark recognising the protocol.

---

## 6. Follow HTTP Stream

**Purpose:** Reconstruct HTTP communication to understand the context of a request.

**Steps:**
1. Find a relevant HTTP packet.
2. Right-click the packet.
3. Select **Follow > HTTP Stream**.
4. Examine the reconstructed request and response data.

**What you can find:**
- HTTP methods and requested URIs.
- Submitted data, when readable.
- Server responses and status codes.
- Headers and authentication information.
- Returned webpages or API responses.

**Example:**

An attacker sends:

`POST /admin/blackout`

This confirms that a POST request targeted `/admin/blackout`.

Following the stream may reveal:
- Data submitted with the request.
- The server's response.
- Whether the server reported success or failure.
- Additional context about the requested action.

**Important:** A successful HTTP response doesn't automatically prove that the intended application action occurred.

**Note:** One TCP stream can contain multiple HTTP requests and responses. Encrypted HTTPS content requires suitable decryption before it can be read.

---

## 7. Key Terminology

- **Packet:** A unit of transmitted network data.
- **PCAP/PCAPNG:** Files containing captured network packets.
- **Source:** The address sending a packet.
- **Destination:** The address receiving a packet.
- **IP Address:** A network-layer address identifying a device or interface.
- **Port:** A number identifying a network service or communication endpoint.
- **Protocol:** Rules governing network communication.
- **URI:** Identifies a requested resource, such as `/login`.
- **HTTP Method:** Request type, such as GET, POST, PUT, or DELETE.
- **Header:** Additional information included in a request or response.
- **User-Agent:** Client software identifier, which can be spoofed.
- **Status Code:** Server response indicating the HTTP request's outcome.
- **Stream:** A conversation reconstructed from related packets.
- **Display Filter:** Displays matching packets without removing the others.
- **Payload:** Data carried inside a packet.
- **TLS:** Protocol used to encrypt and protect network communications.

---

## 8. Investigating an Attack

A simple workflow for examining suspicious HTTP activity.

### Step 1: Identify Web Activity

**Filter:** `http`

Find HTTP requests and responses.

### Step 2: Identify Attacker Requests

**Filter:** `http.request`

Look for suspicious methods, URIs, and source addresses.

### Step 3: Investigate Submitted Data

**Filter:** `http.request.method == "POST"`

Look for submissions, uploads, or requests that may change application state.

### Step 4: Identify Suspicious Endpoints

**Filter:** `http.request.uri contains "admin"`

Look for administrative paths or potentially sensitive resources.

### Step 5: Examine Server Responses

**Filter:** `http.response`

Look for status codes and response content that help explain the outcome.

### Step 6: Follow the Conversation

Right-click a relevant packet and select **Follow > HTTP Stream**.

Inspect the request and response together.

### Step 7: Correlate the Evidence

Compare:
- Source and destination addresses.
- HTTP methods and URIs.
- Submitted data.
- Response codes and content.
- Timing and related requests.

**Remember:** A request proves that traffic was sent, not necessarily that the requested action succeeded.

---

## 9. Quick Investigation Tips

- **Start Broad:** Use `http`, then narrow your investigation.
- **Check Addresses:** Identify which devices are communicating.
- **Check Methods:** POST, PUT, and DELETE may indicate attempted changes.
- **Check URIs:** Look for login pages, admin endpoints, and unusual paths.
- **Check Responses:** HTTP 200 doesn't guarantee application-level success.
- **Follow Streams:** Read requests and responses together for context.
- **Check Timestamps:** Establish the order of events.
- **Check Encryption:** HTTPS payloads are normally unreadable without decryption.
- **Protect Credentials:** Captured tokens, cookies, and passwords may be sensitive.
- **Avoid Assumptions:** Confirm suspected actions using multiple pieces of evidence.

---

## 10. Golden Rule

**Filter → Identify → Follow Stream → Correlate → Conclude**

Never confuse an attempted action with a confirmed successful attack.
