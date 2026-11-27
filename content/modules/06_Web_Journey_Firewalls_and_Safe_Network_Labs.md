# 🛡️ MODULE 06
# The Web Journey, Firewalls & Safe Network Labs

### From a browser request to a secure connection: packet journeys, DNS, TCP, TLS, stateful firewall rules, evidence-based diagnostics, and browser developer tools

---

> **The big question:** What really happens between pressing **Enter** in a browser and seeing a web page—and how can we tell whether a problem is caused by the browser, DNS, the local network, a firewall, the Internet path, or the remote server?

| Module guide | Details |
|---|---|
| Module | 06 — The Web Journey, Firewalls & Network Troubleshooting Labs |
| Topics | Topic 12: The website request journey · Topic 13: Firewalls · Topic 14: Safe troubleshooting · Topic 15: Practical network labs |
| Main practical tools | Terminal / Command Prompt, `ipconfig`, `ip addr`, `arp`, `nslookup`, `ping`, browser DevTools |
| Learning approach | Follow the data, inspect the evidence, test one hypothesis at a time |

## 🚦 Start Here — How to Use This Module

This module is part of **The Chronicles of Lab 404** by Team Whoisosy. It is the detailed Markdown source behind our Study Guide, Test Bank, slides and videos. New here? Read [`00_Start_Here_Module_Overview.md`](../00_Start_Here_Module_Overview.md) first.

| | |
|---|---|
| **Topics** | 12 · How data travels to a website · 13 · Firewalls · 14 · Safe, evidence-based troubleshooting · 15 · Network labs |
| **Time** | about 4 hours for the core route (+1.5 hours optional) |
| **Before you start** | Module 05. |
| **You need** | Your own laptop with a web browser. Every lab has an offline version. |
| **Same ideas in our other resources** | Study Guide Case Files B4–B7 · Slides 51–59 · Video 03 *The Great Packet Race*, 4:31–7:20 · Test Bank questions tagged [B4], [B5], [B6], [B7], [B2 · B3 · B4] |

**How each topic works.** Every topic follows the same five steps:

1. 🧪 **Story:** a short Lab 404 case with Dr. Ada Lin, Byte and Inspector Ping sets the problem.
2. ✍️ **Predict:** write down your best guess *before* reading on.
3. 📖 **Learn:** short explanations, figures and worked examples.
4. ✋ **Do:** a checkpoint, activity or lab.
5. ✅ **Check:** compare with the [Answer Key](#answer-key-module-06) at the end of the module. Answers are never placed directly under the questions.

**Core route and optional sections.** Sections marked ⭐ *Going further* are optional extensions for curious learners. You can skip them: they are not needed for the checkpoints, the Study Guide or the Test Bank.

### Learning path

| Section | Type |
|---|---|
| **[🌍 Topic 12: How Data Travels from Your Computer to a Website](#-topic-12-how-data-travels-from-your-computer-to-a-website)** | |
| [1. The Journey Behind One Press of Enter](#1-the-journey-behind-one-press-of-enter) | 📖 Learn |
| [2. The Eight Stages at a Glance](#2-the-eight-stages-at-a-glance) | 📖 Learn |
| [3. Stage 1 — The Browser Parses the URL](#3-stage-1--the-browser-parses-the-url) | 📖 Learn |
| [4. Stage 2 — Check the Browser and Operating-System DNS Caches](#4-stage-2--check-the-browser-and-operating-system-dns-caches) | 📖 Learn |
| [5. Stage 3 — DNS Resolution](#5-stage-3--dns-resolution) | 📖 Learn |
| [6. Stage 4 — Transport Connection and TLS Security](#6-stage-4--transport-connection-and-tls-security) | 📖 Learn |
| [7. Stage 5 — The Local LAN Hop](#7-stage-5--the-local-lan-hop) | 📖 Learn |
| [8. Stage 6 — Global WAN Routing and NAT](#8-stage-6--global-wan-routing-and-nat) | 📖 Learn |
| [9. Stage 7 — Web Server Processing and the HTTP Response](#9-stage-7--web-server-processing-and-the-http-response) | 📖 Learn |
| [10. Stage 8 — Browser Rendering](#10-stage-8--browser-rendering) | 📖 Learn |
| [11. The Internet vs. the World Wide Web](#11-the-internet-vs-the-world-wide-web) | 📖 Learn |
| **[🛡️ Topic 13: Firewalls — Host vs. Network, 5-Tuple, Stateful Inspection & Security Limits](#-topic-13-firewalls--host-vs-network-5-tuple-stateful-inspection--security-limits)** | |
| [12. What a Firewall Does](#12-what-a-firewall-does) | 📖 Learn |
| [13. The 5-Tuple: How a Network Flow Is Identified](#13-the-5-tuple-how-a-network-flow-is-identified) | 📖 Learn |
| [14. How Firewall Rules Are Evaluated](#14-how-firewall-rules-are-evaluated) | 📖 Learn |
| [15. Stateful Inspection vs. Stateless Filtering](#15-stateful-inspection-vs-stateless-filtering) | 📖 Learn |
| [16. Rule Shadowing: When a Broad Rule Makes a Specific Rule Useless](#16-rule-shadowing-when-a-broad-rule-makes-a-specific-rule-useless) | 📖 Learn |
| [17. The Security Limits of a Firewall](#17-the-security-limits-of-a-firewall) | 📖 Learn |
| **[🩺 Topic 14: Basic Safety and Evidence-Based Troubleshooting](#-topic-14-basic-safety-and-evidence-based-troubleshooting)** | |
| [18. Never Unplug the Shared Router First](#18-never-unplug-the-shared-router-first) | 📖 Learn |
| [19. Read the Symptom Before Choosing a Test](#19--read-the-symptom-before-choosing-a-test) | ⭐ Optional |
| [20. A Layer-by-Layer Troubleshooting Method](#20--a-layer-by-layer-troubleshooting-method) | ⭐ Optional |
| **[🧪 Topic 15: Network Lab Day — See Your Own Network](#-topic-15-network-lab-day--see-your-own-network)** | |
| [21. Lab 15.1 — See Your Own Network (Read-Only Commands)](#21-lab-151--see-your-own-network-read-only-commands) | ✋ Do |
| [22. Lab 15.2 — Observe the HTTPS Request in Browser DevTools](#22-lab-152--observe-the-https-request-in-browser-devtools) | ✋ Do |
| [23. Lab 15.3 — The Shadowed Rule Firewall Challenge](#23-lab-153--the-shadowed-rule-firewall-challenge) | ✋ Do |
| [24. Lab 15.4 — Reconstruct the Eight-Stage Website Journey](#24-lab-154--reconstruct-the-eight-stage-website-journey) | ✋ Do |
| [25. Lab 15.5 — Paper Case: The Portal That Will Not Load](#25-lab-155--paper-case-the-portal-that-will-not-load) | ✋ Do |
| [26. Knowledge Check](#26-knowledge-check) | ✅ Review |
| [27. Scenario-Based Assessment](#27-scenario-based-assessment) | ✋ Do |
| [28. Final Summary](#28-final-summary) | ✅ Review |
| [✅ Answer Key — Module 06](#-answer-key--module-06) | ✅ Check |

---

## 🎯 Learning Objectives

By the end of this module, you should be able to:

1. Describe the main stages involved when a browser opens a website.
2. Explain the roles of URL parsing, DNS caching, DNS resolution, routing, NAT, TCP, TLS, HTTP, and browser rendering.
3. Distinguish the Internet from the World Wide Web.
4. Explain the TCP three-way handshake and the purpose of a TLS handshake.
5. Describe how a local Ethernet or Wi-Fi frame reaches the default gateway when the destination is on a remote network.
6. Explain why MAC addresses change at routed network hops while IP addresses are generally used for end-to-end routing.
7. Distinguish host-based firewalls from network firewalls.
8. Identify the five fields in a network flow's 5-tuple.
9. Evaluate a simple first-match firewall rule table and explain implicit deny.
10. Explain stateful inspection and how it differs from stateless packet filtering.
11. Identify common firewall limitations and explain why an allowed HTTPS connection does not prove that a downloaded file is safe.
12. Describe a network problem with evidence (what fails, for whom, what still works) and report it, without changing shared equipment.
13. Use read-only network commands to inspect local IP configuration, ARP entries, and DNS resolution.
14. Use browser DevTools to inspect requests, response headers, status codes, and timing information.
15. Identify a shadowed firewall rule and explain how rule ordering can weaken a security policy.

## 🧭 Module Map

```mermaid
flowchart TD
    A["Open a website"] --> B["URL and browser processing"]
    B --> C["DNS lookup"]
    C --> D["Transport connection"]
    D --> E["TLS security"]
    E --> F["Local network and WAN routing"]
    F --> G["Web server response"]
    G --> H["Browser rendering"]
    I["Firewall policy"] --> J["5-tuple and direction"]
    J --> K["Rule evaluation"]
    K --> L["State tracking"]
    M["Troubleshooting"] --> N["Identify scope"]
    N --> O["Collect evidence"]
    O --> P["Test one layer at a time"]
    P --> Q["Document findings"]
```

## 📚 Contents

- [Part I — The eight-stage website journey](#part-i--the-eight-stage-website-journey)
- [Part II — Firewalls and traffic control](#part-ii--firewalls-and-traffic-control)
- [Part III — Safe, evidence-based troubleshooting](#part-iii--safe-evidence-based-troubleshooting)
- [Part IV — Practical network labs](#part-iv--practical-network-labs)
- [Part V — Review and assessment](#part-v--review-and-assessment)
- [Glossary](#-glossary)
- [References and image credits](#-references-and-further-reading)

---

# PART I — THE EIGHT-STAGE WEBSITE JOURNEY

# 🌍 Topic 12: How Data Travels from Your Computer to a Website

> 🧪 **Lab 404 Case File B4 · 45 min**  
> *You type example.com and a page appears in half a second. What happened, in order?*
>
> **Byte:** I typed `https://example.com`, pressed Enter, and half a second later the page was there. That's too fast for anything complicated to happen!
>
> **Inspector Ping:** In that half-second your laptop asked for directions, shook hands with a server across the world, agreed on a secret code, and received the page in dozens of packets. Let's slow it down.
>
> ✍️ **Predict first.** Write the following in the order you think they happen: *encrypted connection set up · page drawn on screen · find the website's IP address · send the request for the page*.
>
> Write your answer down before you read on. You will check it in the [Answer Key](#ak-06-t12).


## 1. The Journey Behind One Press of Enter

You type:

```text
https://www.example.com/index.html
```

Then you press **Enter**. The browser eventually displays the requested page. The visible action is simple, but the process involves several systems working together:

- the browser interprets the URL;
- the operating system and browser check available name-resolution information;
- DNS may be queried to find an IP address;
- the computer establishes or reuses a transport connection;
- TLS protects the communication when HTTPS is used;
- the local network forwards traffic to the default gateway;
- routers move packets between networks;
- the remote server processes the request and returns a response;
- the browser parses and renders the returned resources.

The original lesson organizes this into eight stages. The stages below retain that learning structure while adding important details about modern web communication.

![TCP three-way handshake sequence](../images/tcp-tls-handshakes.png)

*Figure 6.1 — The TCP three-way handshake (SYN, SYN-ACK, ACK) followed by the TLS 1.3 handshake, then the encrypted request and response.*


## 2. The Eight Stages at a Glance

| Stage | Main activity | Key component or protocol | Main question answered |
|---:|---|---|---|
| 1 | Parse the URL | Browser, CPU, RAM | What resource is being requested? |
| 2 | Check local name information | Browser / OS caches | Do we already know the destination address? |
| 3 | Resolve the domain name | DNS | Which IP address should be contacted? |
| 4 | Establish secure transport | TCP + TLS, or QUIC + TLS for HTTP/3 | How will the client and server communicate securely? |
| 5 | Deliver traffic across the local LAN | NIC, access point, switch, default gateway | How does the packet leave the local network? |
| 6 | Forward traffic across the WAN | NAT, ISP, routers | How does the packet reach the remote network? |
| 7 | Process the request and return a response | Web server, HTTP | What response does the server send? |
| 8 | Build and display the page | Browser engine, CPU, GPU | How does received content become pixels? |

### Complete journey diagram

```mermaid
flowchart TD
    A["1. Browser parses URL"] --> B["2. Check browser / OS DNS cache"]
    B --> C{"3. Address already known?"}
    C -->|"No"| D["Query DNS resolver"]
    C -->|"Yes"| E["Use cached address"]
    D --> E
    E --> F["4. Establish transport and security"]
    F --> G["5. Send through NIC and local LAN"]
    G --> H["Default gateway / router"]
    H --> I["6. ISP and WAN routing"]
    I --> J["7. Web server processes HTTP request"]
    J --> K["Encrypted response returns"]
    K --> L["8. Browser parses, lays out, and paints page"]
```

> **Timing note:** The original lesson uses “400 milliseconds” as an engaging illustration. It is not a guaranteed page-load time. Actual performance depends on DNS caching, network latency, connection reuse, server response time, page size, browser processing, and many other factors.

---

## 3. Stage 1 — The Browser Parses the URL

A URL (Uniform Resource Locator) identifies a resource and provides information about how to access it.

Consider:

```text
https://www.example.com:443/index.html?mode=student#overview
```

| URL component | Example | Meaning |
|---|---|---|
| Scheme | `https` | The communication scheme |
| Hostname | `www.example.com` | The server name to resolve |
| Port | `443` | The destination service port; 443 is the default for HTTPS |
| Path | `/index.html` | The requested resource path |
| Query string | `?mode=student` | Additional request parameters |
| Fragment | `#overview` | A location within the resource, normally handled by the browser |

The browser interprets the URL and determines what resource it should request. It may also apply browser policies, extensions, cached information, and security checks.

### Why the port matters

A port number identifies a transport-layer endpoint on a host.

Common examples include:

| Port | Common service |
|---:|---|
| TCP 80 | HTTP |
| TCP 443 | HTTPS over TCP |
| UDP 443 | Commonly used by HTTP/3 over QUIC |
| TCP 22 | SSH |
| UDP/TCP 53 | DNS, depending on the query and transport |

**Important modern distinction:** HTTPS does not always mean TCP. HTTP/1.1 and HTTP/2 commonly use TLS over TCP. HTTP/3 uses QUIC over UDP and incorporates TLS 1.3 into the QUIC connection setup. Therefore, a modern browser may use UDP port 443 rather than TCP port 443 for an HTTPS website.

---

## 4. Stage 2 — Check the Browser and Operating-System DNS Caches

Before sending a new DNS query, the browser and operating system may already have address information available.

A simplified lookup sequence is:

1. The browser checks its own relevant cache.
2. The operating system checks its DNS cache and local name-resolution configuration.
3. If no usable answer is available, the system asks a configured DNS resolver.
4. The resolver may answer from its own cache or perform additional DNS queries.

Caching reduces repeated lookups and can shorten the time needed to connect to a website.

### What is a DNS cache?

A DNS cache stores recently obtained DNS records for a limited period. The record's Time to Live (TTL) helps determine how long the answer may be cached.

For example:

```text
www.example.com → an IP address
```

The mapping is not necessarily permanent. The answer can change over time, and different resolvers may return different addresses because of content delivery networks, geographic routing, or service configuration.

**Practical implication:** If a DNS answer is cached, the browser may not show a new DNS lookup phase for every request.

---

## 5. Stage 3 — DNS Resolution

The Domain Name System (DNS) translates domain names into records that applications can use. A common task is resolving a hostname to an IP address.

Example:

```text
www.example.com
       |
       | DNS lookup
       v
IP address returned by DNS
```

The original lesson uses `93.184.216.34` as an illustrative answer. Treat it as an example, not a permanent address: DNS answers can change, and a hostname may resolve to more than one address.

### 5.1 The DNS resolver

A client commonly sends a query to a configured recursive resolver. The resolver may already have a cached answer. If it does not, it can query the DNS hierarchy to obtain the answer.

A simplified iterative resolution path is:

```mermaid
sequenceDiagram
    participant C as Client
    participant R as Recursive Resolver
    participant Root as Root DNS
    participant TLD as TLD DNS
    participant A as Authoritative DNS
    C->>R: Resolve www.example.com
    R->>Root: Query for .com
    Root-->>R: Referral to .com name servers
    R->>TLD: Query for example.com
    TLD-->>R: Referral to authoritative name servers
    R->>A: Query for www.example.com
    A-->>R: DNS record / answer
    R-->>C: Return answer
```

### 5.2 Common DNS record types

| Record | Purpose | Example use |
|---|---|---|
| A | Maps a hostname to an IPv4 address | `www.example.com → IPv4` |
| AAAA | Maps a hostname to an IPv6 address | `www.example.com → IPv6` |
| CNAME | Identifies an alias for another domain name | An alias points to a canonical hostname |
| MX | Identifies mail servers for a domain | Receiving email |
| NS | Identifies authoritative name servers | Delegation of DNS responsibility |
| TXT | Stores text information associated with a name | Domain verification and email-security policies |

### 5.3 ⭐ DNS transport: a useful qualification

> ⭐ **Going further (optional).** This section goes beyond the beginner core. Skip it on a first reading: it is not needed for the checkpoints, the Study Guide or the Test Bank.

Traditional DNS queries commonly use UDP port 53. TCP port 53 is also used in circumstances such as large responses and zone transfers. Other DNS transport methods exist, including DNS over TLS (DoT) and DNS over HTTPS (DoH).

The important learning point is that DNS resolution is a separate step from downloading a web page.

> **DNS finds information about the destination. It does not download the website's HTML, CSS, JavaScript, or images.**

---

## 6. Stage 4 — Transport Connection and TLS Security

Once the client has an address, it needs a way to communicate with the destination service.

### 6.1 TCP three-way handshake

For a typical HTTPS connection using TCP, the client and server establish a TCP connection through three messages:

1. **SYN:** The client requests to start a TCP connection.
2. **SYN-ACK:** The server acknowledges the request and sends its own synchronization information.
3. **ACK:** The client acknowledges the server's response.

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Web Server
    C->>S: SYN
    S-->>C: SYN-ACK
    C->>S: ACK
    Note over C,S: TCP connection is established
```

The handshake establishes the TCP connection. It does not itself encrypt the HTTP content.

### 6.2 TLS handshake

TLS (Transport Layer Security) provides security for communication. In a typical HTTPS-over-TCP connection, TLS is negotiated after the TCP connection is established.

TLS helps provide:

- **Confidentiality:** encryption protects data from being read by unauthorized observers.
- **Integrity:** cryptographic protection helps detect unauthorized modification.
- **Authentication:** certificate validation helps the client verify the server's identity.

A simplified TLS 1.3 sequence:

1. The client sends a ClientHello with supported cryptographic options.
2. The server responds with its selected parameters and certificate-related information.
3. The client validates the server certificate and completes the required handshake messages.
4. Both sides derive session keys.
5. Application data is exchanged using encryption.

TLS 1.3's full handshake is designed to reduce handshake latency compared with older TLS versions. A typical full TLS 1.3 handshake uses one round trip after the underlying TCP connection is established. Session resumption can have different timing characteristics.

### 6.3 ⭐ HTTP/3: the modern alternative to the TCP path

> ⭐ **Going further (optional).** This section goes beyond the beginner core. Skip it on a first reading: it is not needed for the checkpoints, the Study Guide or the Test Bank.

HTTP/3 changes the transport arrangement:

| Traditional HTTPS path | HTTP/3 path |
|---|---|
| HTTP over TLS over TCP | HTTP over QUIC |
| TCP connection setup | QUIC connection setup |
| TLS handshake follows TCP setup | TLS 1.3 is integrated into QUIC |
| Commonly TCP port 443 | Commonly UDP port 443 |
| TCP stream behavior | QUIC streams with independent stream-level delivery |

QUIC is a secure, multiplexed transport built on UDP. HTTP/3 uses QUIC and TLS 1.3 rather than the traditional TCP-plus-TLS arrangement.

**Why this matters in troubleshooting:** A firewall policy that blocks UDP traffic can prevent HTTP/3 from being used. A browser may then fall back to a TCP-based HTTP version if the server and client support it.

---

## 7. Stage 5 — The Local LAN Hop

The destination web server is usually outside the laptop's local subnet. The laptop therefore needs to send the packet to its **default gateway**.

Example configuration:

```text
Laptop IPv4:       192.168.1.10
Subnet mask:       255.255.255.0
Default gateway:   192.168.1.1
Website IP:        93.184.216.34   (illustrative)
```

The laptop compares the destination address with its own subnet information. Since the website address is outside `192.168.1.0/24`, the laptop sends the traffic to the default gateway.

### 7.1 The important IP-versus-MAC distinction

For this first local hop:

- the **destination IP address** in the IP packet identifies the remote web server;
- the **destination MAC address** in the local Ethernet or Wi-Fi frame identifies the default gateway's local network interface.

```mermaid
flowchart LR
    A["Laptop<br/>IP: 192.168.1.10"] --> B["Wi-Fi Access Point"]
    B --> C["Switch / local LAN"]
    C --> D["Default Gateway<br/>192.168.1.1"]
    D --> E["Remote web server<br/>93.184.216.34"]
```

This is a key networking principle: the local frame is addressed to the next hop, while the IP packet is routed toward the final destination.

### 7.2 Why ARP may be involved

In an IPv4 Ethernet LAN, the laptop needs the MAC address of its default gateway. If the mapping is not already cached, ARP can discover it.

A simplified exchange:

```text
Laptop broadcasts:
"Who has 192.168.1.1?"

Gateway replies:
"192.168.1.1 is at AA:BB:CC:DD:EE:FF"
```

For IPv6, Neighbor Discovery (NDP), rather than ARP, performs the corresponding link-neighbor discovery functions.

---

## 8. Stage 6 — Global WAN Routing and NAT

After the local frame reaches the default gateway, the router forwards the IP packet toward the next network.

A typical home IPv4 network uses private addresses internally. The router may perform Network Address Translation (NAT), commonly Port Address Translation (PAT), so multiple private devices can share a public IPv4 address.

### 8.1 Simplified NAT example

Before translation:

```text
Private source:      192.168.1.10:51520
Destination:         93.184.216.34:443
```

After the home router performs address and port translation:

```text
Public source:       203.0.113.25:62001
Destination:         93.184.216.34:443
```

These values are illustrative. The public address and translated source port depend on the network.

### 8.2 What changes at each router hop?

At each routed hop:

- the router removes the incoming link-layer frame;
- it examines the IP packet and selects the next hop;
- it updates the IP TTL (IPv4) or Hop Limit (IPv6);
- it builds a new link-layer frame for the next link.

Therefore, the **link-layer source and destination MAC addresses are local to each link** and normally change when a packet crosses a router.

The destination IP address is generally used end-to-end for routing, but it is not an absolute invariant: NAT, proxies, tunnels, load balancers, and other network services can alter or encapsulate addressing information.

```mermaid
flowchart LR
    A["Laptop LAN<br/>192.168.1.10"] --> B["Home router<br/>NAT / gateway"]
    B --> C["ISP access network"]
    C --> D["ISP backbone router"]
    D --> E["Transit / peering network"]
    E --> F["Destination network"]
    F --> G["Web server"]
```

### 8.3 What is a router hop?

A hop is one forwarding step from one router to the next. A packet may cross several routers before reaching the destination network.

Routers use routing tables and forwarding information to choose the next hop. The route may vary according to network conditions and routing policy.

---

## 9. Stage 7 — Web Server Processing and the HTTP Response

When the request reaches the web server, the server processes it according to the requested method, path, headers, application logic, and available resource.

An illustrative request:

```http
GET /index.html HTTP/1.1
Host: www.example.com
Accept: text/html
```

An illustrative successful response:

```http
HTTP/1.1 200 OK
Content-Type: text/html
```

### 9.1 Common HTTP status codes

| Status | Meaning | Typical interpretation |
|---:|---|---|
| 200 | OK | The request succeeded |
| 301 | Moved Permanently | The resource has a permanent redirect |
| 302 | Found | The resource is temporarily redirected |
| 304 | Not Modified | A cached representation may be reused |
| 400 | Bad Request | The server could not process the request as sent |
| 401 | Unauthorized | Authentication is required or has failed |
| 403 | Forbidden | The server refuses the request |
| 404 | Not Found | The requested resource was not found |
| 500 | Internal Server Error | The server encountered an unexpected condition |
| 502 | Bad Gateway | A gateway or proxy received an invalid upstream response |
| 503 | Service Unavailable | The service is temporarily unable to handle the request |
| 504 | Gateway Timeout | A gateway or proxy did not receive a timely upstream response |

### 9.2 The response travels back

The server's response travels through the network toward the client. Stateful network devices may recognize the returning packets as part of an established connection.

For HTTPS, application data is protected by TLS or by the security mechanisms integrated into QUIC for HTTP/3.

A page may require more than one request. The initial HTML can reference CSS, JavaScript, images, fonts, and other resources. The browser requests these resources as needed, often with substantial concurrency.

---

## 10. Stage 8 — Browser Rendering

Receiving the HTML does not mean the page is already displayed. The browser must process the response and construct the visual result.

A simplified rendering sequence:

1. **Receive response data:** the browser obtains the response through the network stack.
2. **Parse HTML:** the browser builds the Document Object Model (DOM).
3. **Parse CSS:** the browser builds the CSS Object Model (CSSOM).
4. **Execute JavaScript:** scripts may modify the DOM, request additional resources, or change page behavior.
5. **Build the render tree:** relevant DOM and style information is combined.
6. **Layout:** the browser calculates the size and position of elements.
7. **Paint:** visual properties are drawn.
8. **Composite:** browser rendering layers are combined for display.

```mermaid
flowchart TD
    A["HTML response"] --> B["Parse HTML"]
    B --> C["DOM tree"]
    D["CSS resources"] --> E["Parse CSS"]
    E --> F["CSSOM"]
    C --> G["Combine DOM + CSSOM"]
    F --> G
    G --> H["Render tree"]
    H --> I["Layout"]
    I --> J["Paint"]
    J --> K["Composite"]
    K --> L["Pixels on screen"]
    M["JavaScript"] -. "Can update DOM / styles and trigger work" .-> C
    M -.-> H
```

### Why a page may continue loading after it first appears

A browser can display meaningful content before every resource has finished loading. Images, fonts, advertisements, analytics scripts, embedded content, and other resources may continue to arrive after the initial HTML response.

**Important:** The GPU can assist with graphics and compositing, but browser rendering is a coordinated process involving CPU work, memory, browser engines, and sometimes GPU acceleration.

---

## 11. The Internet vs. the World Wide Web

These terms are related but do not mean the same thing.

| Internet | World Wide Web (WWW) |
|---|---|
| Global infrastructure connecting networks | A system of linked resources and applications that operates over the Internet |
| Includes routers, IP networks, fiber, Wi-Fi, and transport protocols | Uses URLs, HTTP/HTTPS, HTML, and browser software |
| Supports many services | One major service that uses the Internet |
| Also carries email, SSH, messaging, games, and other traffic | Primarily associated with websites and web applications |

The Web is commonly associated with the work of Tim Berners-Lee at CERN around 1989–1990. It is one service that uses the Internet; it is not the Internet itself.


### ✋ Checkpoint — Topic 12 (Case File B4)

Answer from memory first, then check the [Answer Key](#ak-06-t12).

1. Why is DNS needed before the TCP handshake?
2. Which address changes at every router: MAC or IP?
3. What three protections does TLS provide?

**Remember:**

- URL → DNS → gateway/ARP → TCP handshake → TLS → HTTP request → response → render.
- MAC addresses change at every hop; the destination IP stays the same (NAT changes the source IP at the home router).
- HTTPS encrypts and authenticates the connection; it does not guarantee the content is safe.

---

# PART II — FIREWALLS AND TRAFFIC CONTROL

# 🛡️ Topic 13: Firewalls — Host vs. Network, 5-Tuple, Stateful Inspection & Security Limits

> 🧪 **Lab 404 Case File B5 · 45 min**  
> *"The firewall allowed it, so the file must be safe." Is Byte right?*
>
> **Byte:** My download passed through the firewall, so it must be safe!
>
> **Inspector Ping:** Byte, a firewall is a gatekeeper with a list. It checks *where* traffic comes from and goes to, not whether the parcel contains something harmful.
>
> ✍️ **Predict first.** A firewall has two rules: "Rule 1: ALLOW TCP port 443" and "Rule 2: BLOCK TCP port 443 from 203.0.113.9". A packet arrives from 203.0.113.9 to port 443. Is it allowed or blocked?
>
> Write your answer down before you read on. You will check it in the [Answer Key](#ak-06-t13).


## 12. What a Firewall Does

A firewall controls network traffic according to a security policy. Depending on its type and configuration, it can allow, block, log, or otherwise handle traffic that enters or leaves a host or network.

A firewall can help enforce boundaries between systems with different trust levels.

![Firewall gateway between an internal network and an external network](../images/firewall-gatekeeper.jpg)

*Figure 6.2 — A firewall as a gatekeeper between networks: it checks each parcel against its list, but a parcel wrapped as a gift can still contain a problem.*

### 12.1 A firewall is not an antivirus guarantee

Imagine a user downloads an unfamiliar executable from an HTTPS website. The firewall permits the connection because the traffic matches an allowed rule for web communication.

Does that prove the downloaded file is safe?

**No.** A basic packet-filtering or stateful firewall may permit traffic based on network and transport information without examining the safety of the downloaded program.

HTTPS protects communication in transit. It does not guarantee that the server, website, download, or file is trustworthy.

### 12.2 Host firewall vs. network firewall

| Type | Where it operates | Main purpose | Example |
|---|---|---|---|
| **Host-based firewall** | On an individual computer or server | Controls traffic to and from that endpoint | Windows Defender Firewall, macOS application firewall, Linux `nftables` / `ufw` configuration |
| **Network firewall** | Between network segments or at a network boundary | Controls traffic crossing a network boundary | Campus perimeter firewall, office gateway firewall |
| **Next-Generation Firewall (NGFW)** | Commonly at network boundaries or internal segmentation points | Adds capabilities such as application awareness, intrusion prevention, and advanced policy controls | Enterprise security appliance |
| **Web Application Firewall (WAF)** | In front of a web application or API | Inspects HTTP(S) application traffic for web-specific attack patterns | Protection for a public web application |

A host firewall protects one endpoint even when it moves between networks. A network firewall can enforce shared rules for many devices. Organizations often use both.

---

## 13. The 5-Tuple: How a Network Flow Is Identified

A common way to describe a transport-layer network flow is the **5-tuple**.

![The five header fields (the 5-tuple) that a basic firewall inspects](../images/firewall-five-fields.png)

*Figure 6.3 — The five header fields (the 5-tuple) that a basic firewall inspects. Allowing port 443 does not check what the encrypted contents are.*


It contains:

1. Source IP address
2. Destination IP address
3. Transport protocol
4. Source port
5. Destination port

Direction, interface, zone, connection state, and other metadata can also be included in firewall policy decisions. They are useful rule attributes, but they are not additional fields in the basic 5-tuple.

### 13.1 Example 5-tuple

A laptop initiates an HTTPS connection to a web server:

| Field | Example |
|---|---|
| Source IP | `192.0.2.10` |
| Destination IP | `198.51.100.20` |
| Protocol | TCP |
| Source port | `51520` |
| Destination port | `443` |

The source port is often an ephemeral port selected by the operating system. The destination port identifies the service endpoint being contacted.

### 13.2 Common protocol and port examples

| Protocol / port | Common use |
|---|---|
| TCP 443 | HTTPS over TCP |
| UDP 443 | Commonly HTTP/3 over QUIC |
| TCP 80 | HTTP |
| TCP 22 | SSH |
| UDP/TCP 53 | DNS |
| ICMP | Network diagnostic and control messages; it does not use TCP/UDP port numbers |

**Important:** A port number is meaningful together with its transport protocol. TCP 443 and UDP 443 are not the same flow.

---

## 14. How Firewall Rules Are Evaluated

Many firewall rule sets use an ordered, first-match model. In that model, rules are checked from top to bottom, and the first rule that matches the traffic determines the action.

The exact evaluation model depends on the firewall product and policy system. The examples below deliberately use a simple first-match model for learning.

### 14.1 Example firewall rule table


![An example firewall rule table, read from the top](../images/firewall-rule-table.png)

*Figure 6.4 — An example firewall rule table, read from the top: the first matching rule decides, and anything that matches no rule is blocked by the default rule.*

| Order | Source IP | Destination IP | Protocol | Source port | Destination port | Action |
|---:|---|---|---|---|---:|---|
| Rule 1 | `192.0.2.10` | `198.51.100.20` | TCP | Any | 443 | **ALLOW** |
| Rule 2 | `192.0.2.10` | `198.51.100.20` | TCP | Any | 22 | **BLOCK** |
| Default | Any | Any | Any | Any | Any | **BLOCK** |

The default block is called an **implicit deny** when the policy blocks traffic that has not matched an explicit allow rule.

### 14.2 Evaluate four test cases

**Test Case 1**

```text
Source:      192.0.2.10
Destination: 198.51.100.20
Protocol:    TCP
Dest port:   443
```

Result: Rule 1 matches. **ALLOW.**

**Test Case 2**

```text
Source:      192.0.2.10
Destination: 198.51.100.20
Protocol:    TCP
Dest port:   22
```

Result: Rule 1 does not match the destination port. Rule 2 matches. **BLOCK.**

**Test Case 3**

```text
Source:      192.0.2.10
Destination: 198.51.100.30
Protocol:    TCP
Dest port:   443
```

Result: The destination IP does not match Rule 1 or Rule 2. The traffic reaches the default policy. **BLOCK.**

**Test Case 4**

```text
Source:      192.0.2.10
Destination: 198.51.100.20
Protocol:    UDP
Dest port:   443
```

Result: The protocol does not match the TCP rules. The traffic reaches the default policy. **BLOCK.**

### 14.3 Rule-evaluation diagram


![Top-down, first-match processing ending in a default block, plus stateful tracking of retu](../images/firewall-first-match.png)

*Figure 6.5 — Top-down, first-match processing ending in a default block, plus stateful tracking of return traffic.*

```mermaid
flowchart TD
    A["Packet arrives"] --> B["Evaluate Rule 1"]
    B --> C{"All required fields match?"}
    C -->|"Yes"| D["Apply Rule 1 action"]
    C -->|"No"| E["Evaluate Rule 2"]
    E --> F{"All required fields match?"}
    F -->|"Yes"| G["Apply Rule 2 action"]
    F -->|"No"| H["Continue through rules"]
    H --> I["No rule matches"]
    I --> J["Apply default policy: BLOCK"]
```

### 14.4 Why implicit deny is useful

An implicit-deny policy follows the principle that traffic should not be allowed unless there is a defined reason to permit it.

This can reduce unintended exposure. However, a deny-by-default policy still needs carefully designed allow rules so that legitimate services can operate.

---

## 15. Stateful Inspection vs. Stateless Filtering

### 15.1 Stateless packet filtering

A stateless filter evaluates packets individually against configured criteria. It does not maintain the same connection-state awareness as a stateful firewall.

It may examine fields such as:
- source and destination IP;
- protocol;
- source and destination port;
- direction or interface, depending on the implementation.

### 15.2 Stateful inspection

A stateful firewall tracks information about active network conversations in a **state table** or connection-tracking table.

When an outbound connection is allowed, the firewall records information about the flow. When matching response traffic returns, the firewall can recognize it as part of an established or related session.

```mermaid
sequenceDiagram
    participant C as Internal Client
    participant F as Stateful Firewall
    participant S as External Server
    C->>F: Outbound TCP connection request
    Note over F: Evaluate policy and create connection state
    F->>S: Forward permitted traffic
    S-->>F: Response traffic
    Note over F: Match response to established state
    F-->>C: Permit matching response
    S-->>F: Unsolicited new connection attempt
    Note over F: No matching state – evaluate inbound policy
```

### 15.3 What stateful inspection does—and does not do

Stateful inspection helps distinguish expected response traffic from an unsolicited new connection. It does not automatically make all traffic safe.

A stateful firewall can still allow:
- malicious downloads over permitted services;
- phishing pages;
- compromised websites;
- malware communication over allowed channels;
- harmful activity that originates from an already compromised endpoint.

State tracking is a traffic-control feature, not a complete malware-detection system.

---

## 16. Rule Shadowing: When a Broad Rule Makes a Specific Rule Useless

A **shadowed rule** is a rule that can never be reached because an earlier rule already matches the same traffic.

Consider this rule added at the top:

| Order | Source | Destination | Protocol | Destination port | Action |
|---:|---|---|---|---|---|
| Rule 0 | `192.0.2.10` | Any | TCP | Any | **ALLOW** |
| Rule 1 | `192.0.2.10` | `198.51.100.20` | TCP | 443 | ALLOW |
| Rule 2 | `192.0.2.10` | `198.51.100.20` | TCP | 22 | **BLOCK** |
| Default | Any | Any | Any | Any | BLOCK |

If `192.0.2.10` attempts to connect to TCP port 22, Rule 0 matches first because it allows any TCP destination port. Rule 2 is never reached for that traffic.

```mermaid
flowchart TD
    A["TCP traffic from 192.0.2.10"] --> B["Rule 0: ALLOW TCP to Any destination / port"]
    B --> C["First match: ALLOW"]
    C --> D["Rule 2 is never evaluated for this flow"]
    D --> E["SSH block is shadowed"]
```

### How to avoid rule shadowing

- Prefer narrow, least-privilege allow rules.
- Place exceptions and restrictions carefully according to the firewall's documented evaluation model.
- Review broad rules for unintended overlap.
- Test representative traffic after a policy change.
- Review logs and rule-hit counters where available.
- Document why each rule exists and who owns it.

There is no universal rule-ordering instruction that applies to every firewall product. Always confirm how the specific platform evaluates policy, including whether it uses first-match, priority, zones, chains, or another model.

---

## 17. The Security Limits of a Firewall

A firewall is one layer in a broader security strategy.

### 17.1 Why HTTPS does not mean a download is safe

HTTPS can protect the connection between a client and a server. It does not prove that:
- the website is honest;
- the website has not been compromised;
- the downloaded file is harmless;
- the user is not being tricked;
- the server's content is appropriate for the user.

A valid TLS certificate helps authenticate control of a domain according to certificate-validation rules. It is not a certification that the site's content is benign.

### 17.2 Additional security controls

| Security control | Main purpose |
|---|---|
| Anti-malware / endpoint protection | Detects or blocks malicious files and behaviors |
| Endpoint Detection and Response (EDR) | Monitors endpoint activity and supports investigation and response |
| Secure web gateway / URL filtering | Applies policies to web access |
| Intrusion Detection System (IDS) | Detects suspicious activity and generates alerts |
| Intrusion Prevention System (IPS) | Can block or disrupt detected malicious traffic |
| Web Application Firewall (WAF) | Filters HTTP requests targeting web applications |
| Application control | Restricts which software may execute |
| Multi-Factor Authentication (MFA) | Adds authentication factors beyond a password |
| Backups and recovery plans | Support restoration after data loss or ransomware |
| Security updates | Fix known software vulnerabilities |
| User awareness | Helps users recognize phishing and unsafe downloads |

### 17.3 Four security properties emphasized in this lesson

The original material highlights confidentiality, authentication, integrity, and nonrepudiation. These are important properties, but they should be understood alongside the widely used **CIA triad**: confidentiality, integrity, and availability.

![The four security goals used in this module](../images/four-security-pillars.png)

*Figure 6.6 — The four security goals used in this module: confidentiality, integrity, availability and authentication.*


| Property | Meaning | Example mechanism |
|---|---|---|
| **Confidentiality** | Only authorized parties should be able to read protected information | Encryption such as TLS |
| **Authentication** | Verify the identity of a user, device, or service | MFA, certificates |
| **Integrity** | Detect unauthorized changes to information | Cryptographic hashes, HMAC, authenticated encryption |
| **Nonrepudiation** | Provide evidence supporting the origin and integrity of an action or message | Digital signatures, supported by trustworthy key management and processes |
| **Availability** | Keep systems and information accessible when needed | Redundancy, backups, resilience, capacity management |

A hash such as SHA-256 can detect changes when compared against a trusted value, but a plain hash alone does not prove who created the data. HMAC uses a shared secret to authenticate and protect integrity. Digital signatures use asymmetric cryptography and can support evidence of origin, although nonrepudiation also depends on key control, identity proofing, policy, and legal context.


### ✋ Checkpoint — Topic 13 (Case File B5)

Answer from memory first, then check the [Answer Key](#ak-06-t13).

1. What is the difference between a host firewall and a network firewall?
2. How does a stateful firewall let reply packets back in, without allowing every inbound connection?
3. Name two threats a firewall cannot stop.

**Remember:**

- Firewalls compare traffic with rules (5-tuple), top-down, first match wins, default deny.
- Stateful firewalls allow replies to connections that started inside.
- Rule order matters: broad rules can shadow specific ones.
- "Allowed" does not mean "safe": firewalls are one layer of defence.

---

# PART III — SAFE, EVIDENCE-BASED TROUBLESHOOTING

# 🩺 Topic 14: Basic Safety and Evidence-Based Troubleshooting

> 🧪 **Lab 404 Case File B6 · 35 min**  
> *"The Wi-Fi is broken!" shouts the whole class. How would a detective find out what is really wrong?*
>
> **Byte:** At 10:15 everyone shouted "The Wi-Fi is broken!" I almost restarted the lab router.
>
> **Inspector Ping:** Stop! Never change shared equipment on a guess. First collect evidence: What exactly fails? Since when? For whom? What still works?
>
> ✍️ **Predict first.** Your laptop can open the lab printer's web page at `192.168.1.20`, but not `www.bit.edu.cn`. Is the Wi-Fi broken? Which part of the network do you suspect?
>
> Write your answer down before you read on. You will check it in the [Answer Key](#ak-06-t14).


> 🧭 **Beginner scope for this topic.** You will **not** repair a real network here, and you should never change shared equipment such as the classroom router. As a beginner your job is to **observe and report**: describe the problem precisely, find out what still works, and give clear evidence to the person who looks after the network. The deeper diagnostic tables later in this topic are marked ⭐ *Going further*.


## 18. Never Unplug the Shared Router First

Imagine one student cannot open a website during an online examination. Restarting the classroom router immediately may disconnect every student, teacher, and shared device.

A better approach is **evidence-based troubleshooting**:

1. Identify exactly what is failing.
2. Determine whether the problem affects one user, one device, one application, or many users.
3. Check what still works.
4. Test one likely cause at a time.
5. Record observations before changing settings.
6. Escalate to the network administrator when the issue is outside your authority.

### 18.1 Start by identifying the scope

| Scope | Example | Initial interpretation |
|---|---|---|
| One website | Only one portal fails | The domain, remote service, route, or a site-specific policy may be involved |
| One application | Browser works, one app fails | Application configuration or service-specific connectivity may be involved |
| One device | Other laptops work normally | Local device configuration, NIC, Wi-Fi, or endpoint firewall may be involved |
| Many devices on one LAN | Several users lose external access | Shared gateway, DNS, ISP, or network policy may be involved |
| Local devices work, external sites fail | Printing works but web browsing fails | Local LAN may be operating while WAN or DNS access is impaired |

### 18.2 ⭐ A safe troubleshooting decision tree

> ⭐ **Going further (optional).** This section goes beyond the beginner core. Skip it on a first reading: it is not needed for the checkpoints, the Study Guide or the Test Bank.

```mermaid
flowchart TD
    A["User reports a connection problem"] --> B{"Does the issue affect other devices?"}
    B -->|"No"| C["Inspect the affected device"]
    B -->|"Yes"| D{"Do local LAN services still work?"}
    C --> E{"Can the device reach its gateway?"}
    E -->|"No"| F["Check Wi-Fi / cable / NIC / IP configuration"]
    E -->|"Yes"| G{"Can it reach an external IP?"}
    G -->|"No"| H["Investigate router WAN / ISP / route / policy"]
    G -->|"Yes"| I{"Can it resolve domain names?"}
    I -->|"No"| J["Investigate DNS configuration / resolver"]
    I -->|"Yes"| K["Investigate application / remote server / TLS"]
    D -->|"Yes"| H
    D -->|"No"| L["Investigate local LAN, access point, switch, or gateway"]
```

This diagram is a guide for narrowing the problem. Real networks can have multiple simultaneous faults, and a failed test does not always identify one unique cause.

---

## 19. ⭐ Read the Symptom Before Choosing a Test

> ⭐ **Going further (optional).** This section goes beyond the beginner core. Skip it on a first reading: it is not needed for the checkpoints, the Study Guide or the Test Bank.


![Read-only checks and what common browser errors point to](../images/troubleshooting-commands.png)

*Figure 6.7 — Read-only checks and what common browser errors point to: NAME_NOT_RESOLVED suggests DNS or spelling; CONNECTION_TIMED_OUT suggests the server or a firewall.*

| Observed symptom | Possible area | Safe initial check |
|---|---|---|
| `ERR_NAME_NOT_RESOLVED` for one site while other sites work | Typo, domain configuration, or DNS response for that name | Check spelling and use `nslookup <domain>` |
| `ERR_CONNECTION_TIMED_OUT` for one portal while other sites work | Remote server, routing, filtering, or service availability | Compare from another authorized device; record the URL, time, and exact error |
| No external sites load on multiple laptops, but local printing works | WAN, upstream routing, DNS, or shared policy | Check the actual default gateway; compare gateway and external-IP reachability |
| One laptop cannot connect to Wi-Fi | Wireless association, credentials, radio, driver, or access point | Check Wi-Fi status and whether other devices can connect |
| Browser works by IP but not by domain name | DNS resolution | Inspect DNS configuration and query the resolver |
| Local printer cannot be reached | Local subnet, ARP/NDP, Wi-Fi AP, switch, printer, or endpoint policy | Check local IP settings and printer reachability |
| HTTPS certificate warning appears | Certificate validity, hostname mismatch, system clock, TLS interception, or server configuration | Record the warning; do not bypass it for sensitive activity |
| Connection is slow but does not fail | Latency, packet loss, congestion, server response, or device load | Compare latency, timing, and performance across more than one destination |

### 19.1 Why one test is not enough

- A successful ping to the gateway shows that one local IP path is working; it does not prove that DNS or Internet access works.
- A successful ping to an external IP suggests some IP connectivity, but it does not prove that HTTPS is allowed.
- A failed ping does not necessarily mean the destination is down. Some networks block or deprioritize ICMP.
- A successful DNS lookup does not prove that the web server is reachable.
- A successful TCP connection does not prove that the application request will succeed.

Use several independent observations before drawing a conclusion.

---

## 20. ⭐ A Layer-by-Layer Troubleshooting Method

> ⭐ **Going further (optional).** This section goes beyond the beginner core. Skip it on a first reading: it is not needed for the checkpoints, the Study Guide or the Test Bank.

| Layer / area | Question | Evidence to collect |
|---|---|---|
| Physical / wireless | Is the device connected to Wi-Fi or Ethernet? | Link status, Wi-Fi association, cable and port indicators |
| Local configuration | Does the device have a valid IP configuration? | IP address, subnet mask or prefix, gateway, DNS server |
| Local link | Can the device communicate with its gateway or local peer? | Gateway test, ARP table, local device test |
| Network routing | Can traffic reach an external IP? | Ping where permitted, route tracing, gateway information |
| DNS | Can the hostname be resolved? | `nslookup` result and configured resolver |
| Transport | Can the client establish the required connection? | Browser error, connection diagnostics, permitted port test |
| TLS / security | Does certificate validation succeed? | Browser security details, certificate hostname and validity |
| Application | Does the service return the expected response? | HTTP status, response headers, server-side error information |


### ✋ Checkpoint — Topic 14 (Case File B6)

Answer from memory first, then check the [Answer Key](#ak-06-t14).

1. Why is `169.254.x.x` a useful clue?
2. Name two read-only commands and what each tests.
3. What is the difference between confidentiality and integrity?

**Remember:**

- Record exact observations: what, when, who, error text, what still works.
- Narrow by scope, then test up the layers: link → IP → gateway → Internet IP → DNS → application.
- Observe before changing; never experiment on shared equipment; report clearly.

---

# PART IV — PRACTICAL NETWORK LABS

# 🧪 Topic 15: Network Lab Day — See Your Own Network

> 🧪 **Lab 404 Case File B7 · 60 min**  
> *Can you find your own IP, MAC and gateway, and watch a web page load packet by packet?*
>
> **Dr. Ada Lin:** You've read about IP addresses, ARP and DNS. Today you'll find all of them on your own laptop.
>
> **Inspector Ping:** Read-only commands only. We observe; we don't change anything.


> **Safety first:** Perform these exercises only on a device and network you are authorized to inspect. The commands in this section are intended for observation and basic connectivity testing. Do not change router, firewall, DNS, or IP settings during the labs unless an instructor or administrator has explicitly authorized the change.

## 21. Lab 15.1 — See Your Own Network (Read-Only Commands)

> 🔒 **Safe-use rules for this lab.** Run these commands only on **your own laptop**. Steps 1–3 only *read* information and change nothing. Steps 4–5 send a few small test messages: do them only on your home network or when your teacher allows it. Never scan other people's devices.
>
> **No terminal, or not allowed to use one?** Use the offline sample output in Figure 6.8 and the real terminal screenshot in Figure 6.9 to fill in the worksheet.

![Offline sample of network settings](../images/offline-network-sample.png)

*Figure 6.8 — Offline sample output for this lab: IP 192.168.1.10/24, gateway 192.168.1.1, and the printer at 192.168.1.20 with its MAC address in the ARP cache.*

![Terminal screenshot showing a MAC address, IP address and default gateway](../images/terminal-network-config.png)

*Figure 6.9 — A real terminal session (Linux) reading the network card's MAC address, the IP address and the default gateway. Only reading commands were used.*


### Objective

Inspect your own network configuration, local ARP cache, and DNS resolution.

### Tools

- Windows: Command Prompt or PowerShell
- macOS: Terminal
- Linux: Terminal

### Step 1 — Inspect IP configuration

**Windows**

```powershell
ipconfig /all
```

**Linux**

```bash
ip addr
ip route
```

**macOS**

```bash
ifconfig
route -n get default
```

Look for:

| Field | What it tells you |
|---|---|
| IPv4 address | The device's IPv4 address |
| Subnet mask / prefix | Which addresses are considered local |
| Default gateway | The next-hop router used for remote destinations |
| DNS server | The resolver configured for name lookups |
| Physical / MAC address | The link-layer address of the network interface |

Example configuration:

```text
IPv4 Address:      192.168.1.10
Subnet Mask:       255.255.255.0
Default Gateway:   192.168.1.1
DNS Server:        192.168.1.1
```

Your actual values will differ. Do not assume every network uses `192.168.1.1`.

### Step 2 — Inspect the ARP cache

```bash
arp -a
```

The output may show IP-to-MAC mappings known to the local system.

Example:

```text
Internet Address      Physical Address
192.168.1.1           aa-bb-cc-dd-ee-ff
192.168.1.20          11-22-33-44-55-66
```

**Interpretation:**

- An entry may represent a recently contacted local IPv4 neighbor.
- The table is a cache, not a complete list of every device on the network.
- Entries can expire or disappear.
- Different interfaces can have different neighbor information.
- IPv6 uses Neighbor Discovery rather than ARP.

### Step 3 — Query DNS


![A real terminal session in a sandbox without Internet access](../images/terminal-dns-lookup.png)

*Figure 6.10 — A real terminal session in a sandbox without Internet access: the DNS server is configured, but the name lookup fails. This is exactly the kind of evidence to record, not a reason to change settings.*

```bash
nslookup example.com
```

The output normally identifies the DNS server used and one or more returned records.

Example format:

```text
Server:  resolver.example
Address: 192.168.1.1

Name:    example.com
Address: <DNS answer>
```

The returned address can vary. Do not expect every resolver or every date to produce exactly the same answer.

**Observation:** `nslookup` requests DNS information. It does not download the website's HTML page.

### Step 4 — Test the local gateway (only with permission)

First identify the actual default gateway from Step 1. Then test it.

```bash
ping 192.168.1.1
```

Replace `192.168.1.1` with your actual gateway address.

A reply suggests that the gateway is reachable using ICMP. No reply is not conclusive because some devices or policies block ICMP.

### Step 5 — Test external IP reachability (only with permission)

```bash
ping 8.8.8.8
```

This is an example of an external IP reachability test. It does not test DNS resolution, and ICMP may be filtered by the network or destination.

### Step 6 — Compare name resolution and IP reachability

| Result | Possible interpretation |
|---|---|
| Gateway responds; external IP responds; DNS fails | Investigate DNS configuration or resolver availability |
| Gateway responds; external IP does not | Investigate WAN, routing, filtering, or ICMP policy |
| Gateway does not respond | Check local connection, addressing, gateway selection, or ICMP policy |
| DNS resolves; website still fails | Investigate routing, transport, TLS, remote service, or application behavior |

### Optional: Trace the route

**Windows**

```powershell
tracert example.com
```

**macOS / Linux**

```bash
traceroute example.com
```

A route trace displays the sequence of responding network hops where responses are available. Some routers do not return trace responses, so asterisks do not automatically mean the route is broken.

### Lab worksheet

| Item to record | Your observation |
|---|---|
| Device operating system | |
| Network interface used | |
| IPv4 address | |
| Subnet mask / prefix | |
| Default gateway | |
| DNS resolver | |
| One ARP entry | |
| DNS answer for `example.com` | |
| Gateway test result | |
| External IP test result | |
| One conclusion supported by your evidence | |

**Privacy reminder:** Do not post screenshots containing your public IP address, MAC address, device name, organization name, or other identifying network details in a public forum.

---

## 22. Lab 15.2 — Observe the HTTPS Request in Browser DevTools

### Objective

Inspect a real browser request and identify the request method, status, remote address, headers, and timing information.

### Tools

A current version of Chrome, Edge, or another browser with developer tools.

### Procedure

1. Open the browser.
2. Open Developer Tools:
   - Windows/Linux: `F12` or `Ctrl + Shift + I`
   - macOS: `Cmd + Option + I`
   - Alternatively, right-click the page and select **Inspect**.
3. Select the **Network** panel.
4. If available, enable **Preserve log** so navigation does not immediately clear the request history.
5. Visit `https://example.com`.
6. Reload the page while the Network panel is open.
7. Select the main document request.
8. Inspect the **Headers**, **Response**, and **Timing** sections.

### What to inspect

| DevTools area | What to look for |
|---|---|
| Name | Requested resource or URL |
| Method | For example, `GET` |
| Status | For example, `200`, `301`, or `404` |
| Type | Document, stylesheet, script, image, font, and other resource types |
| Remote address | The network endpoint used for the request, where shown |
| Request headers | Information sent by the browser |
| Response headers | Information returned by the server |
| Initiator | What caused the request |
| Timing | Breakdown of the request's phases |
| Waterfall | Relative start times and durations of requests |

### Understanding the Timing tab

Depending on the browser and connection, timing information may include:

- **Queueing / Stalled:** time before the request can proceed;
- **DNS Lookup:** time spent resolving the hostname;
- **Initial connection:** connection establishment, including relevant transport setup;
- **SSL / TLS:** security negotiation where shown;
- **Request sent:** time spent transmitting the request;
- **Waiting (TTFB):** time until the first response byte arrives;
- **Content Download:** time spent receiving the response body.

**TTFB** means *Time to First Byte*. It includes network delay and the time the server takes to begin producing the response.

### Important observations

- A DNS phase may be absent when the answer is cached.
- Connection setup may be absent when the browser reuses an existing connection.
- TLS timing may not appear as a separate phase for every request.
- HTTP/3 uses QUIC, so the timing display may differ from a TCP-based connection.
- Browser versions use slightly different labels and timing presentations.
- A page's total request count varies by page content, caching, browser behavior, and current site design. Do not expect a fixed number of requests.

### Compare two websites

Repeat the procedure with:

- `https://example.com`
- `https://www.wikipedia.org`

Compare:
- number of requests;
- document status;
- types of resources;
- response sizes;
- request initiators;
- timing and waterfall patterns.

### Lab worksheet

| Question | Your observation |
|---|---|
| What was the main document's HTTP method? | |
| What status code did it return? | |
| What was the content type? | |
| Was a DNS phase visible? | |
| Was a connection reused? | |
| What was the TTFB? | |
| Which resource took the longest? | |
| Did the page request CSS, JavaScript, images, or fonts? | |
| What difference did you observe between the two sites? | |

![Chrome DevTools Network panel reference illustration](../images/offline-timing-waterfall.png)

*Figure 6.11 — Offline sample of a browser timing waterfall: DNS lookup, TCP connection, TLS handshake, request sent, waiting for the server (TTFB) and content download.*

---

## 23. Lab 15.3 — The Shadowed Rule Firewall Challenge

### Scenario

A junior network administrator adds this rule at the top of the example firewall table:

```text
Rule 0
Source:      192.0.2.10
Destination: Any
Protocol:    TCP
Dest port:   Any
Action:      ALLOW
```

The existing lower rule says:

```text
Rule 2
Source:      192.0.2.10
Destination: 198.51.100.20
Protocol:    TCP
Dest port:   22
Action:      BLOCK
```

### Your task

Explain what happens when `192.0.2.10` tries to connect to `198.51.100.20` on TCP port 22.

> ✅ **Check your answer** in the [Answer Key](#ak-06-x1) after you have tried.

### Extension

Modify the policy conceptually so that:
- the intended SSH traffic is blocked;
- the approved HTTPS destination remains reachable;
- other unapproved traffic is denied by the default policy.

Write down the order and purpose of each rule. Do not change a real firewall unless you have explicit authorization.

---

## 24. Lab 15.4 — Reconstruct the Eight-Stage Website Journey

### Scenario

A student opens `https://www.example.com` from a laptop configured as follows:

```text
Laptop IP:        192.168.1.10/24
Default gateway:  192.168.1.1
DNS resolver:     192.168.1.1
Website IP:       Use the answer returned by DNS
```

### Tasks

1. Identify the first component that interprets the URL.
2. Explain what happens if the DNS answer is already cached.
3. Identify the role of DNS if no cached answer is available.
4. Explain the difference between the destination IP and destination MAC on the first LAN hop.
5. Explain why the router may perform NAT.
6. Describe the purpose of the transport connection and TLS.
7. Identify what an HTTP status code tells the browser.
8. Describe how HTML and CSS become visible page content.

> ✅ **Check your answer** in the [Answer Key](#ak-06-x2) after you have tried.

---

## 25. Lab 15.5 — Paper Case: The Portal That Will Not Load

<sub>Answers: [Answer Key](#ak-06-h1)</sub>

**Goal:** practise the beginner troubleshooting habit: observe, compare, report. **Time:** 20 minutes. **You need:** this page only. Nothing is run on a real network.

### Scenario

During a lesson, Leo says: "The internet is broken!" Inspector Ping hands you four evidence cards collected from Leo's laptop.

| Card | Evidence |
|---|---|
| 1 | Other students' laptops open the learning portal normally. |
| 2 | Leo's laptop can print to the lab printer at `192.168.1.20` and can open `www.bit.edu.cn`. |
| 3 | The browser shows `ERR_NAME_NOT_RESOLVED` for `portal.lab404.example`. Leo typed the address from memory. |
| 4 | Settings on Leo's laptop: IP `192.168.1.37/24`, gateway `192.168.1.1`, DNS server `192.168.1.1` (the same as everyone else's). |

### Your tasks

1. **Scope:** is the problem affecting everyone, one device, or one website on one device? Which cards tell you?
2. **What still works?** List two things that prove the Wi-Fi and the Internet connection are working.
3. **Best explanation:** which part of the website journey (Topic 12) failed, and what is the most likely simple cause?
4. **Safe next step:** what should Leo check first, and what must he **not** do?
5. **Report:** if the first check does not help, write a two-sentence report for the teacher using the template below.

### Report template

| Field | Record |
|---|---|
| What fails, exactly | |
| Since when | |
| Who is affected | |
| Exact error message | |
| What still works | |
| What I already checked | |

> ⭐ **Going further (optional).** IT technicians continue with read-only tests such as `nslookup portal.lab404.example` and compare the result with a classmate's laptop. Do this only on your own device and only if your teacher allows it.


### ✋ Checkpoint — Topic 15 (Case File B7)

Answer from memory first, then check the [Answer Key](#ak-06-t15).

1. Which command shows your MAC address on Windows?
2. In DevTools, what does "waiting (TTFB)" measure?
3. Why does a second visit to the same page often skip the DNS and TLS steps?

**Remember:**

- `ipconfig`/`ip addr`, `arp -a`, `nslookup` and `ping` let you see B3's ideas on your own laptop, safely.
- DevTools turns the eight-stage web journey into real, measurable timings.
- Caching and reused connections make repeat visits faster.

---

# PART V — REVIEW AND ASSESSMENT

## 26. Knowledge Check

Try answering these questions before opening the answer sections.

1. What are the eight stages involved in the website journey described in this module?
2. What information does a URL contain?
3. Why might a browser not need to perform a new DNS query for every page request?
4. What is the purpose of DNS?
5. Does DNS download the HTML page?
6. What are the three messages in the TCP three-way handshake?
7. What does TLS provide?
8. How does HTTP/3 differ from the common TCP-based HTTPS path?
9. Why does a laptop use the default gateway when the destination is outside its subnet?
10. What is the difference between the destination IP and destination MAC on the first LAN hop?
11. What does NAT commonly change in a home IPv4 network?
12. Why do link-layer MAC addresses change at routed hops?
13. What is the difference between the Internet and the World Wide Web?
14. What is the difference between a host firewall and a network firewall?
15. What are the five fields in a 5-tuple?
16. What is an implicit-deny policy?
17. What does first-match rule evaluation mean?
18. What is stateful inspection?
19. What is a shadowed firewall rule?
20. Why does an allowed HTTPS connection not prove that a file is safe?
21. What is the difference between confidentiality and authentication?
22. Why is a plain SHA-256 hash not, by itself, proof of who created a file?
23. Why should a technician identify the scope of a problem before changing network equipment?
24. What information can `ipconfig /all` or `ip addr` reveal?
25. What does `arp -a` display?
26. What does `nslookup` test?
27. Why is a failed ping not conclusive proof that a host is offline?
28. What does TTFB mean?
29. Why might the DNS or TLS phases be missing from a browser timing display?
30. What evidence should be included in a network incident report?

> ✅ **Check your answer** in the [Answer Key](#ak-06-x3) after you have tried.

> ✅ **Check your answer** in the [Answer Key](#ak-06-x4) after you have tried.

> ✅ **Check your answer** in the [Answer Key](#ak-06-x5) after you have tried.

---

## 27. Scenario-Based Assessment

### Scenario A — DNS or Web Server?

A student can ping an external IP address, but `www.example.com` does not open. `nslookup www.example.com` returns an error.

**Questions**
- Which service should be investigated first?
- Does successful IP reachability prove DNS is working?
- What additional evidence should be collected?

> ✅ **Check your answer** in the [Answer Key](#ak-06-x6) after you have tried.

### Scenario B — HTTPS Is Allowed, but the File Is Malicious

A firewall allows outbound TCP 443. A user downloads a harmful executable from a malicious website.

**Questions**
- Why did the firewall allow the connection?
- What does HTTPS protect?
- Which additional controls can reduce the risk?

> ✅ **Check your answer** in the [Answer Key](#ak-06-x7) after you have tried.

### Scenario C — A Specific Rule Does Not Work

A firewall administrator blocks TCP port 22 in Rule 8, but SSH connections continue to succeed.

**Questions**
- What should be checked in the earlier rules?
- What does rule shadowing mean?
- Why should the administrator check the product's rule-evaluation model?

> ✅ **Check your answer** in the [Answer Key](#ak-06-x8) after you have tried.

### Scenario D — Local Printing Works, but the Web Does Not

Several devices can print to a local printer, but none can access external websites.

**Questions**
- Which part of the network may still be functioning?
- Which shared components should be investigated?
- Why should the administrator avoid restarting the router as the first action?

> ✅ **Check your answer** in the [Answer Key](#ak-06-x9) after you have tried.

---

## 28. Final Summary

| Concept | Essential point |
|---|---|
| URL parsing | The browser identifies the requested resource and scheme |
| DNS cache | Stores recently obtained name-resolution information |
| DNS | Resolves domain names to records such as IP addresses |
| TCP handshake | SYN → SYN-ACK → ACK |
| TLS | Protects communication through encryption, integrity, and authentication mechanisms |
| HTTP/3 | Uses QUIC over UDP and integrates TLS 1.3 |
| Local LAN hop | The frame is addressed to the next hop, often the default gateway |
| IP address | Used for network-layer addressing and routing |
| MAC address | Used for local link-layer delivery |
| NAT | Translates address information, commonly private IPv4 source address and port |
| Router hop | Forwards a packet to the next network and creates a new link-layer frame |
| HTTP response | Contains a status code, headers, and possibly a response body |
| Browser rendering | Converts HTML, CSS, and other resources into visible content |
| Internet | Global network infrastructure |
| WWW | Web resources and applications that use the Internet |
| Host firewall | Controls traffic for an individual endpoint |
| Network firewall | Controls traffic between network segments |
| 5-tuple | Source IP, destination IP, protocol, source port, destination port |
| First-match model | First matching rule determines the action |
| Implicit deny | Unmatched traffic is denied by the default policy |
| Stateful inspection | Tracks active flows and recognizes matching response traffic |
| Shadowed rule | A rule made unreachable by an earlier matching rule |
| Evidence-based troubleshooting | Tests a hypothesis using observations rather than guessing |
| `ipconfig` / `ip addr` | Inspects local network configuration |
| `arp -a` | Displays cached IPv4-to-MAC mappings |
| `nslookup` | Queries DNS |
| `ping` | Tests reachability using ICMP where permitted |
| DevTools Network panel | Records browser requests, responses, and timing |
| TTFB | Time to First Byte |

---

<a id="answer-key-module-06"></a>

## ✅ Answer Key — Module 06

Try every question, prediction and activity **before** you look here. If your answer differs, reread the section the answer points to.

### A. Predictions and checkpoints

<a id="ak-06-t12"></a>

#### Topic 12 · Case File B4 — prediction and checkpoint

**Prediction (B4).** Find the website's IP address (DNS) → encrypted connection set up (TCP + TLS) → send the request for the page → page drawn on screen.

**Checkpoint (B4).** 1. TCP connects to an IP address and port; the browser only knows the name until DNS provides the IP. 2. The **MAC** address. 3. Confidentiality (encryption), integrity (tamper detection) and authentication (certificate).

<a id="ak-06-t13"></a>

#### Topic 13 · Case File B5 — prediction and checkpoint

**Prediction (B5).** **Allowed.** Rule 1 matches first, so Rule 2 is never checked. Rule 2 is *shadowed*.

**Checkpoint (B5).** 1. A host firewall protects one device and runs on it; a network firewall protects a whole network at its boundary. 2. It records outbound connections it allowed (addresses, ports, state) and only lets in packets that match one of those recorded connections. 3. Any two: malware inside allowed downloads, phishing sites, stolen passwords, an already-infected device inside the network, attacks over allowed ports.

<a id="ak-06-t14"></a>

#### Topic 14 · Case File B6 — prediction and checkpoint

**Prediction (B6).** No. The Wi-Fi and LAN work (you reached the printer). Suspect something **beyond the LAN** (router's Internet link, ISP) or **DNS**.

**Checkpoint (B6).** 1. It is a self-assigned (link-local) address, which shows the device did not get settings from DHCP. 2. Any two: `ipconfig`/`ip addr` (my IP settings), `ping` (reachability), `nslookup` (DNS), `tracert`/`traceroute` (path). 3. Confidentiality means others cannot *read* the data; integrity means the data has not been *changed*.

<a id="ak-06-t15"></a>

#### Topic 15 · Case File B7 — prediction and checkpoint

**Checkpoint (B7).** 1. `ipconfig /all` ("Physical Address"). 2. The time from sending the request until the first byte of the response arrives, which includes the server's processing time and the network round trip. 3. The browser and OS cache the DNS answer, and the browser can reuse an existing secure connection.

### B. Activities, labs and exercises

<a id="ak-06-x1"></a>

#### §23 Lab 15.3 — The Shadowed Rule Firewall Challenge

Under the first-match model used in this lab, Rule 0 matches first. It allows TCP traffic from `192.0.2.10` to any destination and any destination port.

The firewall stops evaluating the rules for that flow. Rule 2 is never reached, so the intended SSH block is shadowed.

**Lesson:** Broad allow rules can unintentionally override narrower restrictions. Use least-privilege policies, review rule overlap, and test policy changes against representative traffic.

<a id="ak-06-x2"></a>

#### §24 Lab 15.4 — Reconstruct the Eight-Stage Website Journey

The browser interprets the URL, checks available name information, and obtains an address if necessary. The device then uses the relevant transport and security mechanisms, sends traffic to the next hop, and relies on routers to reach the remote network. The server returns an HTTP response, and the browser processes the response and its related resources to render the page.

<a id="ak-06-x6"></a>

#### §27 Scenario-Based Assessment — Scenario A — DNS or Web Server?

DNS should be investigated first because the hostname lookup is failing while an external IP test succeeds. IP reachability does not prove name resolution is functioning. Record the configured DNS resolver, the exact lookup error, the time of the test, and whether another authorized resolver or device produces the same result. Do not change DNS settings without permission.

<a id="ak-06-x7"></a>

#### §27 Scenario-Based Assessment — Scenario B — HTTPS Is Allowed, but the File Is Malicious

The firewall rule allowed traffic that matched the permitted network flow. HTTPS protects communication in transit, but it does not guarantee that the content is safe. Endpoint protection, application control, secure web filtering, user awareness, least privilege, and timely updates provide additional layers of defense.

<a id="ak-06-x8"></a>

#### §27 Scenario-Based Assessment — Scenario C — A Specific Rule Does Not Work

Check for an earlier broad allow rule that matches the same SSH traffic. Under first-match evaluation, that rule may prevent Rule 8 from being reached. The administrator must also confirm whether the firewall uses first-match ordering or another policy model.

<a id="ak-06-x9"></a>

#### §27 Scenario-Based Assessment — Scenario D — Local Printing Works, but the Web Does Not

The local LAN may still be functioning. Investigate the default gateway, router WAN connection, ISP service, external routing, DNS, and shared firewall policy. Restarting a shared router can disrupt all users and may erase useful evidence without addressing the cause.

<a id="ak-06-h1"></a>

#### Lab 15.5 — Paper case: the portal that will not load

1. **One website on one device**: other laptops reach the portal (card 1), and Leo's laptop reaches other sites (card 2). 2. Printing to `192.168.1.20` proves the Wi-Fi and LAN work; opening `www.bit.edu.cn` proves the router's Internet link and DNS in general work. 3. **DNS name resolution** (stage 3 of the journey) failed for this one name. With identical network settings to everyone else (card 4), the most likely cause is a **typo in the address** (card 3: typed from memory). 4. Check the spelling of the address, or open the portal from the official link. Do **not** restart the shared router, change DNS settings or turn off the firewall. 5. Example: "Since 10:05, only my laptop cannot open portal.lab404.example: the browser says ERR_NAME_NOT_RESOLVED. Other websites and the printer work, and I have checked the spelling."

### C. Knowledge Check

<a id="ak-06-x3"></a>

#### Knowledge Check (Answer key — Questions 1–10)

1. URL parsing; local cache check; DNS resolution; transport and TLS setup; local LAN hop; WAN routing; server processing and response; browser rendering.
2. Scheme, hostname, optional port, path, query string, and fragment.
3. The browser or operating system may have a valid cached DNS answer, or another local name-resolution mechanism may provide the result.
4. DNS resolves domain names to records such as IP addresses.
5. No. DNS resolves names; the browser separately requests web resources from the server.
6. SYN, SYN-ACK, ACK.
7. TLS provides confidentiality, integrity protection, and authentication mechanisms.
8. Traditional HTTPS commonly uses HTTP over TLS over TCP. HTTP/3 uses HTTP over QUIC, which uses UDP and integrates TLS 1.3.
9. The default gateway forwards traffic toward networks outside the device's local subnet.
10. The destination IP identifies the remote endpoint; the destination MAC identifies the next hop on the local link.

<a id="ak-06-x4"></a>

#### Knowledge Check (Answer key — Questions 11–20)

11. NAT commonly translates a private source IP address and, in many home configurations, a source port to a public address and translated port.
12. MAC addresses are link-layer addresses used for delivery on a particular local link. A router creates a new frame for the next link.
13. The Internet is the global network infrastructure. The Web is an application service that uses the Internet.
14. A host firewall protects an individual endpoint. A network firewall controls traffic between network segments or at a boundary.
15. Source IP, destination IP, transport protocol, source port, destination port.
16. Traffic that does not match an explicit allow rule is denied by the default policy.
17. Rules are checked in order; under this model, the first matching rule determines the action.
18. Stateful inspection tracks active network conversations and can recognize matching response traffic.
19. A rule that is never reached because an earlier rule already matches the same traffic.
20. HTTPS protects communication in transit; it does not guarantee that the content or downloaded file is harmless.

<a id="ak-06-x5"></a>

#### Knowledge Check (Answer key — Questions 21–30)

21. Confidentiality restricts who can read information. Authentication verifies identity.
22. A plain hash can help detect a change if compared with a trusted hash, but it does not authenticate the source by itself.
23. A change to shared equipment can disrupt many users and may not address the actual cause.
24. Interface addresses, subnet masks, gateways, DNS settings, and other interface configuration details.
25. The local system's cached IPv4-to-MAC address mappings.
26. DNS name resolution.
27. ICMP may be blocked or deprioritized even when other services work.
28. Time To First Byte: the time from the start of a request until the first response byte is received.
29. DNS may be cached and a transport connection may be reused; browser timing labels also vary by protocol and browser.
30. Time, affected service and device, exact error, scope, IP configuration, DNS result, connectivity tests, DevTools evidence, and steps already attempted.

---

# 📖 Glossary

| Term | Definition |
|---|---|
| ARP | Address Resolution Protocol; resolves IPv4 addresses to link-layer addresses on a local network |
| Browser cache | Local storage used by a browser to reuse previously obtained resources or information |
| CIA triad | Confidentiality, Integrity, and Availability |
| ClientHello | A TLS handshake message sent by a client |
| DNS | Domain Name System; resolves domain names to DNS records |
| DNS resolver | A service that processes DNS queries on behalf of clients |
| DOM | Document Object Model; the browser's structured representation of an HTML document |
| Default gateway | The router or next-hop device used to reach destinations outside the local subnet |
| Ephemeral port | A temporary source port commonly selected by an operating system for a client connection |
| Firewall | A system that controls traffic according to a security policy |
| HTTP | Hypertext Transfer Protocol |
| HTTPS | HTTP protected by TLS |
| HTTP/3 | HTTP mapped onto the QUIC transport protocol |
| ICMP | Internet Control Message Protocol; used for network control and diagnostic messages |
| Implicit deny | A default policy that denies traffic not explicitly permitted |
| MAC address | Link-layer address used for local network delivery |
| NAT | Network Address Translation |
| NGFW | Next-Generation Firewall |
| NDP | IPv6 Neighbor Discovery Protocol |
| NIC | Network Interface Card |
| Packet | Network-layer data unit |
| Port | Transport-layer endpoint identifier |
| QUIC | Secure, multiplexed transport protocol built on UDP |
| Stateful inspection | Firewall technique that tracks active communication flows |
| Stateless filtering | Packet filtering without the same connection-state tracking |
| TCP | Transmission Control Protocol |
| TLS | Transport Layer Security |
| TTFB | Time to First Byte |
| UDP | User Datagram Protocol |
| URL | Uniform Resource Locator |
| WAF | Web Application Firewall |
| WAN | Wide Area Network |
| WWW | World Wide Web |

---

# 🔗 References and Further Reading

## Standards and technical documentation

1. **IETF — RFC 9110: HTTP Semantics.**  
   https://www.rfc-editor.org/rfc/rfc9110  
   HTTP methods, status codes, fields, and message semantics.

2. **IETF — RFC 8446: The Transport Layer Security (TLS) Protocol Version 1.3.**  
   https://www.rfc-editor.org/rfc/rfc8446  
   TLS 1.3 handshake, cryptographic protection, and protocol behavior.

3. **IETF — RFC 9114: HTTP/3.**  
   https://www.rfc-editor.org/rfc/rfc9114  
   HTTP semantics mapped onto QUIC.

4. **IETF — RFC 9000: QUIC: A UDP-Based Multiplexed and Secure Transport.**  
   https://www.rfc-editor.org/rfc/rfc9000  
   QUIC transport behavior.

5. **IETF — RFC 6335: Internet Assigned Numbers Authority (IANA) Procedures for the Management of the Service Name and Transport Protocol Port Number Registry.**  
   https://www.rfc-editor.org/rfc/rfc6335  
   Service names and transport port-number registration.

6. **NIST — SP 800-41 Rev. 1: Guidelines on Firewalls and Firewall Policy.**  
   https://csrc.nist.gov/pubs/sp/800/41/r1/final  
   Firewall technologies, policy design, deployment, testing, and management.

7. **Microsoft Learn — Windows Firewall.**  
   https://learn.microsoft.com/en-us/windows/security/operating-system-security/network-security/windows-firewall/  
   Windows host firewall concepts and configuration guidance.

8. **Chrome for Developers — DevTools Network Reference.**  
   https://developer.chrome.com/docs/devtools/network/reference/  
   Network request inspection, request details, timing, and waterfall analysis.

9. **Chrome for Developers — Network Panel Overview.**  
   https://developer.chrome.com/docs/devtools/network/  
   Recording and analyzing browser network activity.

### Image credits

All images in this module are stored in [`content/images/`](../images/) and were made by Team Whoisosy for *The Chronicles of Lab 404*: watercolour illustrations, diagrams, terminal screenshots and realistic 3D renders made with the free software Blender. AI image tools assisted with some illustrations, as recorded in our project log. The 3D renders show what real hardware looks like, but they are models, not photographs of specific products. In Stage 2 this module hot-linked images from external websites; in Stage 3 they were replaced with our own files so that the module works offline and contains only material we may redistribute.

| Figure | Shows | File |
|---|---|---|
| 6.1 | The TCP three-way handshake (SYN, SYN-ACK, ACK) followed by the TLS 1.3 handshake, then th… | `tcp-tls-handshakes.png` |
| 6.2 | A firewall as a gatekeeper between networks: it checks each parcel against its list, but a… | `firewall-gatekeeper.jpg` |
| 6.3 | The five header fields (the 5-tuple) that a basic firewall inspects. Allowing port 443 doe… | `firewall-five-fields.png` |
| 6.4 | An example firewall rule table, read from the top: the first matching rule decides, and an… | `firewall-rule-table.png` |
| 6.5 | Top-down, first-match processing ending in a default block, plus stateful tracking of retu… | `firewall-first-match.png` |
| 6.6 | The four security goals used in this module: confidentiality, integrity, availability and… | `four-security-pillars.png` |
| 6.7 | Read-only checks and what common browser errors point to: NAME_NOT_RESOLVED suggests DNS o… | `troubleshooting-commands.png` |
| 6.8 | Offline sample output for this lab: IP 192.168.1.10/24, gateway 192.168.1.1, and the print… | `offline-network-sample.png` |
| 6.9 | A real terminal session (Linux) reading the network card's MAC address, the IP address and… | `terminal-network-config.png` |
| 6.10 | A real terminal session in a sandbox without Internet access: the DNS server is configured… | `terminal-dns-lookup.png` |
| 6.11 | Offline sample of a browser timing waterfall: DNS lookup, TCP connection, TLS handshake, r… | `offline-timing-waterfall.png` |

---

> **Final takeaway:** Opening a website is not one action performed by one device. It is a coordinated sequence involving browser logic, DNS, transport protocols, encryption, local forwarding, Internet routing, server processing, and rendering. Firewalls control which network flows are permitted, but they are only one layer of security. Effective troubleshooting depends on identifying the scope of a problem, collecting reliable evidence, and testing one part of the communication path at a time.
