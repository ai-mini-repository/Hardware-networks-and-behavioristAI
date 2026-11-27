# 🌐 MODULE 05 — NETWORK FUNDAMENTALS, DEVICES & CORE PROTOCOLS
### Packets and Frames, Bandwidth and Latency, Network Scopes, Switches and Routers, Transmission Media, IP and MAC Addressing, DHCP, ARP, DNS, TCP, UDP, and HTTPS/TLS

> **The central idea:** A network allows independent devices to exchange information through shared rules, addressing systems, communication media, and forwarding devices. Understanding how packets travel—and how each network component contributes—makes it easier to diagnose connectivity problems and explain what happens when you open a website, print a document, or join a video call.

![The Lab 404 classroom LAN](../images/classroom-lan.png)

*Figure 5.1 — The Lab 404 classroom LAN. A print job (laptop → access point → switch → printer) stays inside the LAN; a web request must go through the router (default gateway) to the Internet.*

---

## 🚦 Start Here — How to Use This Module

This module is part of **The Chronicles of Lab 404** by Team Whoisosy. It is the detailed Markdown source behind our Study Guide, Test Bank, slides and videos. New here? Read [`00_Start_Here_Module_Overview.md`](../00_Start_Here_Module_Overview.md) first.

| | |
|---|---|
| **Topics** | 9 · Network fundamentals and types · 10 · Network devices and transmission media · 11 · Addresses and protocols |
| **Time** | about 4 hours for the core route (+1 hour optional) |
| **Before you start** | Module 01 (binary, bits vs. bytes) and Module 02 (RAM vs. storage). |
| **You need** | A calculator. |
| **Same ideas in our other resources** | Study Guide Case Files B1–B3 · Slides 38–50 · Video 03 *The Great Packet Race*, 0:35–4:31 · Test Bank questions tagged [B1], [B2], [B3], [B2 · B3 · B4] |

**How each topic works.** Every topic follows the same five steps:

1. 🧪 **Story:** a short Lab 404 case with Dr. Ada Lin, Byte and Inspector Ping sets the problem.
2. ✍️ **Predict:** write down your best guess *before* reading on.
3. 📖 **Learn:** short explanations, figures and worked examples.
4. ✋ **Do:** a checkpoint, activity or lab.
5. ✅ **Check:** compare with the [Answer Key](#answer-key-module-05) at the end of the module. Answers are never placed directly under the questions.

**Core route and optional sections.** Sections marked ⭐ *Going further* are optional extensions for curious learners. You can skip them: they are not needed for the checkpoints, the Study Guide or the Test Bank.

### Learning path

| Section | Type |
|---|---|
| **[Topic 9 — Network Fundamentals and Types](#topic-9--network-fundamentals-and-types)** | |
| [1. The LAN Is Not the Internet](#1-the-lan-is-not-the-internet) | 📖 Learn |
| [2. Why Networks Use Packets and Frames](#2-why-networks-use-packets-and-frames) | 📖 Learn |
| [3. Bandwidth vs. Latency vs. Throughput](#3-bandwidth-vs-latency-vs-throughput) | 📖 Learn |
| [4. Network Scope: PAN, LAN, MAN, and WAN](#4-network-scope-pan-lan-man-and-wan) | 📖 Learn |
| [5. Network Topologies](#5-network-topologies) | 📖 Learn |
| **[Topic 10 — Network Devices and Transmission Media](#topic-10--network-devices-and-transmission-media)** | |
| [6. Why a Home “Wi-Fi Router” Is More Than a Router](#6-why-a-home-wi-fi-router-is-more-than-a-router) | 📖 Learn |
| [7. The Four Core Network Devices](#7-the-four-core-network-devices) | 📖 Learn |
| [8. Transmission Media: Copper, Fiber, and Wi-Fi](#8-transmission-media-copper-fiber-and-wi-fi) | 📖 Learn |
| **[Topic 11 — Network Addresses and Protocols](#topic-11--network-addresses-and-protocols)** | |
| [9. Why Does a Laptop Use Domain, IP, and MAC Addresses?](#9-why-does-a-laptop-use-domain-ip-and-mac-addresses) | 📖 Learn |
| [10. IPv4, IPv6, Subnet Masks, Private IPs, and NAT](#10-ipv4-ipv6-subnet-masks-private-ips-and-nat) | 📖 Learn |
| [11. DHCP — Automatically Configuring a Device](#11-dhcp--automatically-configuring-a-device) | 📖 Learn |
| [12. ARP — Finding a Local MAC Address](#12-arp--finding-a-local-mac-address) | 📖 Learn |
| [13. DNS — Translating Domain Names into IP Addresses](#13-dns--translating-domain-names-into-ip-addresses) | 📖 Learn |
| [14. TCP vs. UDP — Two Transport Protocols](#14-tcp-vs-udp--two-transport-protocols) | 📖 Learn |
| [15. HTTP, HTTPS, and TLS](#15-http-https-and-tls) | 📖 Learn |
| [16. Workflow A — Joining a Wi-Fi Network](#16-workflow-a--joining-a-wi-fi-network) | ✋ Do |
| [17. Workflow B — Printing to a Local Printer](#17-workflow-b--printing-to-a-local-printer) | ✋ Do |
| [18. Workflow C — Opening a Website](#18-workflow-c--opening-a-website) | ✋ Do |
| [19. Workflow D — Diagnosing “The Internet Is Down”](#19-workflow-d--diagnosing-the-internet-is-down) | ✋ Do |
| [20. Activity A — Build the Encapsulation Stack](#20-activity-a--build-the-encapsulation-stack) | ✋ Do |
| [21. Activity B — Transfer-Time Calculations](#21-activity-b--transfer-time-calculations) | ✋ Do |
| [22. Activity C — Same Subnet or Default Gateway?](#22-activity-c--same-subnet-or-default-gateway) | ✋ Do |
| [23. Activity D — Act Out DHCP's DORA](#23-activity-d--act-out-dhcps-dora) | ✋ Do |
| [24. Activity E — Match the Protocol to the Job](#24-activity-e--match-the-protocol-to-the-job) | ✋ Do |
| [25. Knowledge Check](#25-knowledge-check) | ✅ Review |
| [26. Scenario-Based Exercises](#26-scenario-based-exercises) | ✋ Do |
| [27. Practical Troubleshooting Checklist](#27--practical-troubleshooting-checklist) | ⭐ Optional |
| [28. Final Summary](#28-final-summary) | ✅ Review |
| [✅ Answer Key — Module 05](#-answer-key--module-05) | ✅ Check |
| [29. Glossary](#29-glossary) | ✅ Review |
| [30. References and Further Reading](#30-references-and-further-reading) | ✅ Review |

---

## 🧭 Module Roadmap

| Module information | Details |
|---|---|
| Module | 05 — Network Fundamentals, Devices & Core Protocols |
| Topics | Topic 9: Network fundamentals and types; Topic 10: Network devices and transmission media; Topic 11: Network addresses and protocols |
| Central question | How does information move from one device to another, and how do networks know where to send it? |

### 🎯 Learning Objectives

By the end of this module, you should be able to:

1. Explain why a Local Area Network (LAN) can continue to support local communication when the external Internet connection is unavailable.
2. Distinguish packets from frames and describe the basic process of network encapsulation.
3. Explain packet switching and why large messages are divided into smaller units.
4. Distinguish bandwidth, latency, round-trip time, and throughput.
5. Compare PAN, LAN/WLAN, MAN, and WAN by scale and example.
6. Recognize star, mesh, bus, ring, and tree network topologies.
7. Compare client–server and peer-to-peer (P2P) network models.
8. Explain the roles of a NIC, wireless access point, Ethernet switch, and router.
9. Distinguish copper Ethernet, fiber-optic cable, and Wi-Fi radio as transmission media.
10. Explain the difference between domain names, IP addresses, and MAC addresses.
11. Identify IPv4, IPv6, private IPv4 ranges, subnet masks, and the default gateway.
12. Trace the DHCP DORA sequence and explain the purpose of ARP and DNS.
13. Compare TCP and UDP at an introductory level.
14. Explain how HTTPS uses TLS to protect web communication.
15. Trace a local printing request and a web-browsing request through the relevant network components.

### 🗺️ Concept Map

```mermaid
flowchart TD
    A["Computer networks"] --> B["Network scope and design"]
    A --> C["Data movement"]
    A --> D["Devices and media"]
    A --> E["Addressing and protocols"]
    B --> F["PAN • LAN • MAN • WAN"]
    B --> G["Star • Mesh • Bus • Ring • Tree"]
    B --> H["Client–Server • P2P"]
    C --> I["Encapsulation"]
    C --> J["Packets and frames"]
    C --> K["Bandwidth • Latency • Throughput"]
    D --> L["NIC • WAP • Switch • Router"]
    D --> M["Copper • Fiber • Wi-Fi"]
    E --> N["Domain • IP • MAC"]
    E --> O["IPv4 • IPv6 • Subnet • NAT"]
    E --> P["DHCP • ARP • DNS"]
    E --> Q["TCP • UDP • HTTPS/TLS"]
```

---

# PART I — NETWORK FUNDAMENTALS

# Topic 9 — Network Fundamentals and Types

> 🧪 **Lab 404 Case File B1 · 35 min**  
> *A ship's anchor cut an undersea cable. Our video call to Europe slowed down, but it didn't drop. How?*
>
> **Inspector Ping:** Breaking news: a ship dragged its anchor and damaged an undersea fibre cable. Byte's video call to a lab in Europe got choppy for a moment, then carried on.
>
> **Byte:** How can my video still arrive if the road is broken?
>
> **Dr. Ada Lin:** Because your video is not one long stream down one road. It's cut into thousands of small packets, and routers can send them along other paths.
>
> ✍️ **Predict first.** You download a 100 MB file on a "100 Mbps" connection. Guess: about **1 second, 8 seconds or 100 seconds** in the best case?
>
> Write your answer down before you read on. You will check it in the [Answer Key](#ak-05-t9).


## 1. The LAN Is Not the Internet

Imagine a thunderstorm damages the Internet Service Provider's (ISP's) fiber connection outside an office building. External websites such as `google.com` and `youtube.com` become unavailable.

A colleague assumes that all networking has stopped. However, a document can still be sent to a nearby Wi-Fi printer.

Why?

Because the **Local Area Network (LAN)** and the **Internet** are not the same thing.

A LAN connects devices within a limited local area, such as a home, classroom, or office. Local traffic can travel through the local wireless access point and Ethernet switch without needing to leave the building or reach the ISP.

![Home wireless router](../images/home-router-render.jpg)

*Figure 5.2 — A home wireless router (realistic 3D render): a router, a small switch and a Wi-Fi access point in one case.*

### 1.1 Local communication versus Internet communication

**Local communication:**

```text
Laptop ── Wi-Fi ── Access Point / Switch ── Printer
```

**External Internet communication:**

```text
Laptop ── Wi-Fi ── Access Point / Switch ── Router ── ISP ── Internet
```

The first path can remain available when the ISP connection fails. The second path requires the external connection.

### 1.2 What the example teaches

- A network can continue to function locally even if its Internet connection is unavailable.
- A Wi-Fi access point provides wireless connectivity to the local network.
- A switch forwards local Ethernet frames.
- A router forwards packets between different IP networks.
- The Internet is a global network of interconnected networks, not the same thing as one household or office LAN.

---

## 2. Why Networks Use Packets and Frames

Why does a computer not send a 100 MB video as one enormous, uninterrupted transmission?

A shared network must support communication from multiple devices. Dividing data into smaller units makes it possible to share network capacity and manage transmission more flexibly.

### 2.1 Packet switching

**Packet switching** is a method of communication in which data is divided into smaller units and transmitted across a network.

![Packet switching](../images/packet-switching.png)

*Figure 5.3 — Packet switching: the packets of one file may take different routes and are put back in order by the receiver.*


Networks use packet switching for three main reasons:

1. **Line sharing:** Smaller transmissions allow multiple users and applications to share network links instead of one enormous transfer occupying the medium for an extended period.
2. **Error recovery:** Smaller units make it possible for higher-level protocols to recover from missing or corrupted data without restarting an entire large-file transfer.
3. **Flexible forwarding:** Packets can be forwarded through network devices, and different packets may experience different paths or delays.

In this module we use about 1,500 bytes as an example packet size, because that is the usual maximum payload of an Ethernet frame (the MTU). It is a teaching example, not a fixed size for every packet.

### 2.2 Packet versus frame

The terms *packet* and *frame* refer to different layers of network communication.

| Unit | Layer / context | Main role |
|---|---|---|
| Application data | Application layer | The information an application wants to send |
| TCP segment / UDP datagram | Transport layer | Carries transport information and application data |
| IP packet | Network layer | Carries source and destination IP information |
| Ethernet / Wi-Fi frame | Link layer | Carries local-link delivery information |

A common introductory description is:

- **Packet:** the Layer 3 network unit, such as an IP packet.
- **Frame:** the Layer 2 link unit, such as an Ethernet or Wi-Fi frame.

![UDP encapsulation diagram](../images/encapsulation-layers.png)

*Figure 5.4 — Encapsulation as nesting dolls: the Ethernet/Wi-Fi frame wraps the IP packet, which wraps the TCP segment, which wraps the TLS record, which wraps the HTTP request.*

### 2.3 Encapsulation: Wrapping data as it travels down the network stack

When an application sends data, each networking layer adds information needed by the next stage of delivery.

```mermaid
flowchart TD
    A["Application data"] --> B["Add TCP or UDP header"]
    B --> C["Transport segment / datagram"]
    C --> D["Add IP header"]
    D --> E["IP packet"]
    E --> F["Add Ethernet / Wi-Fi link header"]
    F --> G["Link-layer frame"]
    G --> H["Physical transmission"]
```

The receiver processes the information in the reverse direction. This is often called **decapsulation**.

### 2.4 Example: Sending a file

Suppose a user sends a file to another computer.

1. The application provides the file data to the operating system.
2. The transport layer prepares the data using TCP or UDP, depending on the application.
3. The network layer adds IP addressing information.
4. The link layer prepares a frame for the next local network hop.
5. The physical medium carries the encoded signals.
6. The receiving system processes the frame, packet, transport information, and application data.

### 2.5 Why packets may arrive out of order

Packets may experience different delays as they travel through a network. One packet may encounter a busy router or a slower path, while another may arrive sooner.

For TCP communication, sequence information allows the receiving TCP implementation to place received data into the correct order and recover missing data when necessary.

```mermaid
sequenceDiagram
    participant S as Sender
    participant R1 as Network path A
    participant R2 as Network path B
    participant D as Receiver
    S->>R1: Data unit 1
    S->>R2: Data unit 2
    S->>R1: Data unit 3
    R1-->>D: Data unit 1
    R1-->>D: Data unit 3
    R2-->>D: Data unit 2 (later)
    Note over D: TCP uses sequence information to present an ordered byte stream
```

**Important distinction:** IP itself does not promise that every lost packet will be retransmitted. TCP provides reliability and ordered delivery for its byte stream. UDP does not provide the same transport-level recovery service by default.

---

## 3. Bandwidth vs. Latency vs. Throughput

These three terms describe different aspects of network performance. They should not be treated as interchangeable.

### 3.1 Bandwidth — how much data a link can carry

**Bandwidth** describes the capacity of a network connection, commonly expressed in bits per second.

Examples:
- Mbps = megabits per second;
- Gbps = gigabits per second.

The highway analogy is useful: bandwidth is like the number of lanes available for traffic.

A connection with greater bandwidth can potentially carry more data per second.

### 3.2 Latency — how long communication takes

**Latency** describes delay in communication. It is commonly measured in milliseconds (ms).

![A wide motorway (high bandwidth) can still mean a long journey (high latency)](../images/motorway-bandwidth-latency.jpg)

*Figure 5.5 — A wide motorway (high bandwidth) can still mean a long journey (high latency). A narrow bridge nearby is short (low latency) but carries less traffic.*

A useful network measurement is **Round-Trip Time (RTT)**, often called ping: the time for a test message to travel to a destination and for a response to return.

The highway analogy is travel time from City A to City B and back.

Compare two connections:

- A geostationary satellite connection may offer high bandwidth, such as 100 Mbps, while having high latency because the signal travels a long distance to and from the satellite.
- Fiber-optic links can offer high bandwidth and comparatively low latency.

A geostationary satellite orbits about 35,786 km above the equator. A request and its reply must travel up and down twice, so the round trip typically takes around 600 ms, even when the bandwidth is high. Actual latency also depends on the rest of the route and the equipment.

### 3.3 Throughput — what is actually delivered

**Throughput** is the real-world amount of data successfully delivered per unit of time.

Actual throughput may be lower than a link's advertised bandwidth because of:
- protocol headers and other overhead;
- retransmissions;
- congestion;
- device performance;
- firewall and security processing;
- limitations elsewhere along the end-to-end path.

### 3.4 Comparison


![Bandwidth (how wide the road is), latency (how long the trip takes) and throughput (how mu](../images/bandwidth-latency-throughput.png)

*Figure 5.6 — Bandwidth (how wide the road is), latency (how long the trip takes) and throughput (how much actually arrives) are three different measures.*

| Measure | Meaning | Common unit | Example question |
|---|---|---|---|
| Bandwidth | Link capacity | Mbps / Gbps | How much data could this link carry per second? |
| Latency | Communication delay | ms | How long does a response take? |
| RTT / Ping | Round-trip delay | ms | How long does a test message and reply take? |
| Throughput | Actual delivery rate | Mbps / Gbps | How quickly is the file really arriving? |

### 3.5 Why the distinction matters

| Activity | Bandwidth importance | Latency importance |
|---|---|---|
| Downloading a large file | High | Usually less important after the transfer begins |
| Competitive online gaming | Moderate to high | Very high |
| Video conferencing | Sustained bandwidth matters | Low and stable latency is important |
| Loading a simple web page | Depends on page size and resources | Delay can be noticeable |
| Cloud backup | High sustained throughput | Usually less sensitive to small delays |

### 3.6 Worked calculation — ideal download time

Suppose a file is 100 MB and the connection rate is 100 Mbps.

Convert megabytes to megabits:

\[
100\text{ MB} \times 8 = 800\text{ Mb}
\]

Estimate the ideal transfer time:

\[
t = \frac{800\text{ Mb}}{100\text{ Mb/s}} = 8\text{ seconds}
\]

This is an ideal estimate. Real transfer time is affected by protocol overhead, congestion, retransmissions, server capacity, and other conditions.

---

## 4. Network Scope: PAN, LAN, MAN, and WAN

Networks are often classified according to the geographic area they cover.

| Network scope | Typical distance (approximate) | Examples |
|---|---:|---|
| **PAN — Personal Area Network** | 1–10 metres | Bluetooth earbuds, smartwatch, wireless mouse |
| **LAN / WLAN — Local / Wireless Local Area Network** | 10–300 metres | Home, classroom, or office computers and printers |
| **MAN — Metropolitan Area Network** | 1–50 km | University campus buildings or city hospitals linked by fiber |
| **WAN — Wide Area Network** | 100–20,000 km | Networks connecting distant offices and the global Internet |

### 4.1 PAN

A Personal Area Network connects devices around an individual.

Example: a phone connected to wireless earbuds and a smartwatch.

### 4.2 LAN and WLAN

A Local Area Network connects devices in a limited area such as a home, office, or classroom.

A WLAN is a wireless LAN that uses Wi-Fi radio communication.

### 4.3 MAN

A Metropolitan Area Network connects sites across a campus, city, or metropolitan region.

### 4.4 WAN

A Wide Area Network connects networks across large geographic areas. The Internet is the most familiar example of a global network of networks.

---

## 5. Network Topologies

A **network topology** describes how devices and connections are arranged.

![Network topologies](../images/network-scales-topologies.png)

*Figure 5.7 — Left: network scales from PAN to WAN. Right: a star topology (every device connects to a central switch, common in LANs) and a mesh topology (many redundant links, common between routers).*

### 5.1 Common topologies

| Topology | Basic arrangement | Introductory characteristic |
|---|---|---|
| **Star** | Devices connect to a central switch or hub | Common in modern LANs; a central device is important to connectivity |
| **Mesh** | Devices have multiple interconnections | Offers alternative paths when links fail |
| **Bus** | Devices share one main communication cable | Simple historical topology; the shared backbone is a dependency |
| **Ring** | Devices form a closed loop | Data follows the ring arrangement |
| **Tree** | Multiple star-like groups are arranged hierarchically | Supports structured expansion across levels |

### 5.2 Star topology

In a star, end devices connect to a central device, typically an Ethernet switch in a modern wired LAN.

```mermaid
flowchart TD
    S["Central switch"]
    S --- A["PC"]
    S --- B["Printer"]
    S --- C["Server"]
    S --- D["Wireless AP"]
    S --- E["Laptop"]
```

### 5.3 Mesh topology

In a mesh, devices or network nodes have multiple paths between them. A mesh design can improve resilience because communication may continue through another available route when a link fails.

### 5.4 Bus, ring, and tree

- **Bus:** devices share a common backbone.
- **Ring:** devices are connected in a loop.
- **Tree:** groups of devices are organized in a hierarchy.

### 5.5 Client–Server vs. Peer-to-Peer (P2P)

These are network architecture models rather than physical cable layouts.

| Model | How it works | Example |
|---|---|---|
| **Client–Server** | Clients request services or data from a central server | A browser requests a page from a web server |
| **Peer-to-Peer (P2P)** | Participating devices can share resources directly with one another | Peers exchange pieces of a file |

**Key distinction:** A topology describes the arrangement of network connections; client–server and P2P describe how devices provide and consume services.


### ✋ Checkpoint — Topic 9 (Case File B1)

Answer from memory first, then check the [Answer Key](#ak-05-t9).

1. Give two advantages of packet switching.
2. Which is more important for an online game, high bandwidth or low latency? Why?
3. Is email part of the World Wide Web?

**Remember:**

- Data travels as packets that share links, can be rerouted and are resent individually if lost.
- Bandwidth = capacity, latency = delay, throughput = what you actually get.
- PAN < LAN/WLAN < MAN < WAN. The Internet is the network; the Web is one service on it.

---

# PART II — NETWORK DEVICES AND TRANSMISSION MEDIA

# Topic 10 — Network Devices and Transmission Media

> 🧪 **Lab 404 Case File B2 · 40 min**  
> *The Internet is down, yet Byte can still print in the lab. What is really inside the plastic Wi-Fi box?*
>
> **Byte:** The Internet just went down. But I sent my report to the lab printer, and it printed! How?
>
> **Inspector Ping:** Because the printer is on the *local* network. Your print job never needed to leave the building.
>
> **Dr. Ada Lin:** That little box on the wall that everyone calls "the router" is actually three or four different devices squeezed into one case.
>
> ✍️ **Predict first.** Which device do you think decides whether a packet should go to the printer in this room or out to the Internet: the **access point**, the **switch** or the **router**?
>
> Write your answer down before you read on. You will check it in the [Answer Key](#ak-05-t10).


## 6. Why a Home “Wi-Fi Router” Is More Than a Router

A typical home networking device is often called a *Wi-Fi router*. In practice, a consumer home gateway commonly combines several functions inside one enclosure:

1. A **Wireless Access Point (WAP)** for Wi-Fi connections.
2. An **Ethernet switch** for local wired connections.
3. A **router** to connect the local network to other IP networks, such as the ISP network.

![Inside one consumer "Wi-Fi router": (1) a wireless access point, (2) a small switch with LAN ports, and (3) a router that forwards traffic to the ISP](../images/inside-wifi-router.png)

*Figure 5.8 — Inside one consumer "Wi-Fi router": (1) a wireless access point, (2) a small switch with LAN ports, and (3) a router that forwards traffic to the ISP.*

This combination is convenient for homes and small offices. Larger organizations often deploy access points, switches, and routers as separate devices so that each can be positioned and managed according to network requirements.

---

## 7. The Four Core Network Devices


![The three devices inside a home "Wi-Fi router"](../images/ap-switch-router.png)

*Figure 5.9 — The three devices inside a home "Wi-Fi router": an access point (radio), a switch (local cable ports) and a router (the way out to other networks).*
## 7.1 NIC — Network Interface Card

A **Network Interface Card (NIC)** is the hardware interface that connects a device to a network.

A NIC may support:
- Ethernet electrical signaling over copper cable;
- Wi-Fi radio communication;
- a hardware MAC address;
- the framing and transmission functions required by its network interface.

The NIC provides the device with a way to send and receive network traffic.

## 7.2 WAP — Wireless Access Point

A **Wireless Access Point (WAP)** provides Wi-Fi connectivity and bridges wireless devices onto the local network.

![A wireless access point on a ceiling (realistic 3D render)](../images/access-point-render.jpg)

*Figure 5.10 — A wireless access point on a ceiling (realistic 3D render). It turns radio signals from laptops and phones into frames on the wired LAN.*


In the introductory model used in this module:
- wireless clients connect to the access point;
- the access point connects to the wired LAN;
- local traffic can then be forwarded through the switching infrastructure.

A WAP is not the same thing as a router. Its central role is wireless network access and bridging.

## 7.3 Switch — local Layer 2 forwarding

An Ethernet **switch** connects devices inside a LAN.

A Layer 2 switch uses MAC addresses to learn where devices are located. It maintains a MAC address table that associates learned MAC addresses with switch ports.

When a frame arrives, the switch uses its forwarding information to decide where to send the frame.

![Gigabit Ethernet switch](../images/network-switch-render.jpg)

*Figure 5.11 — A 24-port network switch (realistic 3D render). Each cable goes to one device or wall socket; green lights show active links.*

## 7.4 Router — forwarding between IP networks

A **router** connects different IP networks.

It examines destination IP information and forwards packets toward the next network or next hop.

In a home network, the router commonly acts as the **default gateway** for devices on the LAN.

### 7.5 Device comparison

| Device | Main layer in the introductory model | Address / information used | Main job |
|---|---|---|---|
| NIC | Layer 1 / Layer 2 | MAC address and link signaling | Connects the computer to a network medium |
| WAP | Layer 1 / Layer 2 bridge | MAC / link-layer information | Bridges Wi-Fi clients to the wired LAN |
| Switch | Layer 2 — Data Link | MAC address | Forwards local frames within a LAN |
| Router | Layer 3 — Network | IP address | Forwards packets between different IP networks |

### 7.6 Switch vs. router: the local printer example

Suppose:
- laptop IP: `192.168.1.10`;
- printer IP: `192.168.1.20`;
- subnet mask: `255.255.255.0`.

![The local printing path](../images/lan-printing-path.png)

*Figure 5.12 — The local printing path: laptop → access point → switch → printer. The router and the Internet are not involved.*


The two addresses are in the same `/24` subnet in this example. The laptop can communicate with the printer through the local network. It does not need to send the packet to the default gateway for external routing.

```mermaid
flowchart LR
    A["Laptop<br/>192.168.1.10"] --> B["Wi-Fi Access Point"]
    B --> C["Layer 2 Switch"]
    C --> D["Printer<br/>192.168.1.20"]
    C -. "Different-network traffic uses gateway" .-> E["Router / Default Gateway"]
    E --> F["ISP / Internet"]
```

This explains why a local print job can continue even when the Internet connection is unavailable.

---

## 8. Transmission Media: Copper, Fiber, and Wi-Fi

A network needs a medium through which signals travel. Media are either **guided**, using a physical path such as a copper or glass cable, or **unguided**, sending signals through space as radio waves.

### 8.1 Twisted-pair copper Ethernet

Twisted-pair Ethernet cable contains pairs of copper conductors twisted together. The twisting helps reduce electromagnetic interference and crosstalk.

Common cable categories:
- Cat5e;
- Cat6;
- Cat6a.

A twisted-pair Ethernet channel is normally limited to about 100 metres, with speeds from 1 Gbps (Cat5e) up to 10 Gbps (Cat6a), depending on the category and installation.

Common use cases:
- desktop computers;
- wall network outlets;
- Ethernet switches;
- ceiling-mounted wireless access points.

### 8.2 Fiber-optic cable

Fiber-optic cable carries light pulses through glass or other optical material.

![Optical fiber cable](../images/optical-fibre-render.jpg)

*Figure 5.13 — Optical fibre (realistic 3D render). Glass fibres as thin as a hair carry data as pulses of light.*

There are two main types of optical fibre:
- **Single-mode fiber**;
- **Multi-mode fiber**.

Fiber is useful for longer-distance, high-capacity links and is not affected by electromagnetic interference in the same way as copper electrical signaling.

Common use cases:
- campus building connections;
- data-center links;
- telecommunications infrastructure;
- long-distance and undersea network backbones.

### 8.3 Wi-Fi radio waves

Wi-Fi uses electromagnetic radio waves to connect devices without a physical cable.

Wi-Fi uses three frequency bands:
- 2.4 GHz;
- 5 GHz;
- 6 GHz.

The introductory comparison is:
- 2.4 GHz generally offers longer range and better wall penetration;
- 5 GHz and 6 GHz can offer higher speeds, with range and penetration affected by the environment.

Common use cases:
- laptops;
- smartphones;
- tablets;
- mobile devices and robots.

### 8.4 Media comparison

| Medium | Category | Signal type | Source's illustrative distance / speed | Common use |
|---|---|---|---|---|
| Twisted-pair copper (Cat5e/Cat6/Cat6a) | Guided / wired | Electrical signals over twisted copper pairs | Up to 100 m; 1–10 Gbps | PCs, wall jacks, switches, access points |
| Fiber-optic (single-mode / multi-mode) | Guided / wired | Light pulses in optical fiber | 300 m to 100+ km; 10–400+ Gbps | Campus, data center, backbone |
| Wi-Fi (802.11; 2.4/5/6 GHz) | Unguided / wireless | Radio waves | about 30–100 m indoors | Laptops, phones, tablets, mobile devices |

### 8.5 Choosing a medium

| Requirement | Medium to investigate first | Reason |
|---|---|---|
| Fixed desktop connection | Copper Ethernet | Direct wired connection |
| Long building-to-building connection | Fiber | Long-distance, high-capacity link |
| Mobile device access | Wi-Fi | Wireless connectivity |
| Electrically noisy environment | Fiber | Optical transmission is not affected by electrical noise in the same way as copper |
| Flexible device movement | Wi-Fi | No physical cable is required at the client device |


### ✋ Checkpoint — Topic 10 (Case File B2)

Answer from memory first, then check the [Answer Key](#ak-05-t10).

1. What is the difference between a switch and a router?
2. Why does fibre suit long distances better than copper?
3. Your laptop shows full Wi-Fi bars but no web pages load. Name two devices that could still be the problem.

**Remember:**

- NIC connects a device; switch connects devices in a LAN (MAC); AP adds Wi-Fi; router connects networks (IP); modem talks to the ISP line.
- A home "router" combines several devices; local traffic does not need the Internet.
- Copper is cheap but limited to ~100 m; fibre is fast and long-distance; Wi-Fi is convenient but shared and affected by walls.

---

# PART III — NETWORK ADDRESSES AND PROTOCOLS

# Topic 11 — Network Addresses and Protocols

> 🧪 **Lab 404 Case File B3 · 50 min**  
> *Why does every laptop need two different addresses, and who hands them out?*
>
> **Byte:** My network card already has a MAC address burned into it. Why do I also need an IP address? Isn't one address enough?
>
> **Dr. Ada Lin:** Think of your name, your home address and your ID number. Each one is useful for a different job. Networks work the same way.
>
> ✍️ **Predict first.** Laptop `192.168.1.10` with subnet mask `255.255.255.0` wants to reach (a) `192.168.1.20` and (b) `93.184.216.34`. Which one can it reach directly on the LAN, and which must go to the router?
>
> Write your answer down before you read on. You will check it in the [Answer Key](#ak-05-t11).


## 9. Why Does a Laptop Use Domain, IP, and MAC Addresses?

Think of sending a parcel to a person.

![Three identities](../images/name-ip-mac-analogy.png)

*Figure 5.14 — Three identities: the domain name is like a contact name, the IP address like a street address, and the MAC address like an ID badge.*


Think of three kinds of identity:

1. **Human-readable name / domain name:** easy for people to remember, but a network needs an address to deliver traffic.
2. **IP address:** identifies a device or interface at the network layer and supports routing between networks.
3. **MAC address:** used for local link-layer delivery on a network segment.

These addresses serve different purposes. They are not interchangeable.

### 9.1 Domain name

A domain name such as:

```text
www.example.com
```

is easier for people to remember than a numerical IP address.

The Domain Name System (DNS) looks up information associated with domain names, commonly including IP addresses used to reach services.

### 9.2 IP address

An IP address is used at the network layer.

Examples:

```text
192.168.1.10
93.184.216.34
```

IP addressing is hierarchical and supports routing between networks.

### 9.3 MAC address

A MAC address is used for link-layer communication.

Example:

```text
A4:83:E7:12:9B:04
```

A switch uses MAC address information to forward local Ethernet frames.

**Conceptual distinction:** An IP address helps route traffic between networks. A MAC address is used to deliver a frame over a local link. A domain name provides a human-friendly name that can be resolved through DNS.

---

## 10. IPv4, IPv6, Subnet Masks, Private IPs, and NAT

## 10.1 IPv4

IPv4 uses 32-bit addresses, commonly written in dotted-decimal notation.

Example:

```text
192.168.1.10
```

The theoretical address count is:

\[
2^{32} = 4,294,967,296
\]

This is approximately 4.3 billion possible IPv4 address values.

### 10.2 Private IPv4 address ranges

RFC 1918 reserves three IPv4 address blocks for private internets:

| Private range | CIDR notation |
|---|---|
| `10.0.0.0` – `10.255.255.255` | `10.0.0.0/8` |
| `172.16.0.0` – `172.31.255.255` | `172.16.0.0/12` |
| `192.168.0.0` – `192.168.255.255` | `192.168.0.0/16` |

These addresses are used inside private networks and are not globally routed as public IPv4 addresses.

### 10.3 NAT — Network Address Translation

**Network Address Translation (NAT)** changes address information as packets pass through a network boundary.

A common home-network example is that multiple private LAN devices share an external public IPv4 address when communicating with the Internet.

### 10.4 Subnet masks

A **subnet mask** identifies which part of an IPv4 address represents the network prefix and which part identifies a host within that subnet.

Example:

```text
IP address:  192.168.1.10
Subnet mask: 255.255.255.0
CIDR:        /24
```

In this example:
- network prefix: `192.168.1`;
- host portion: `.10`.

### 10.5 Same subnet or different network?

Consider these two examples using a `/24` subnet mask.

![Comparing 192](../images/subnet-mask-check.png)

*Figure 5.15 — Comparing 192.168.1.10 and 192.168.1.20 with mask 255.255.255.0: the network parts match, so the frame goes straight through the switch.*


**Example A — local destination**

```text
Source:      192.168.1.10
Destination: 192.168.1.20
Mask:        255.255.255.0
```

Both addresses have the same first three octets. In this example, they are in the same subnet. The sending laptop can send a frame directly on the local network after resolving the destination's link-layer address.

**Example B — remote destination**

```text
Source:      192.168.1.10
Destination: 93.184.216.34
Mask:        255.255.255.0
```

The destination is outside the local `/24` subnet. The sending laptop therefore sends the traffic to its configured default gateway.

```mermaid
flowchart TD
    A["Source: 192.168.1.10 /24"] --> B{"Is destination in 192.168.1.0/24?"}
    B -->|"Yes"| C["Resolve local MAC and send through LAN"]
    B -->|"No"| D["Send frame to default gateway MAC"]
    D --> E["Router forwards IP packet toward another network"]
```

### 10.6 IPv6

IPv6 uses 128-bit addresses, commonly written as hexadecimal groups.

Example:

```text
2001:0db8:85a3::8a2e:0370:7334
```

The theoretical address space is:

\[
2^{128} \approx 3.4 \times 10^{38}
\]

IPv6 provides a vastly larger address space than IPv4.

---

## 11. DHCP — Automatically Configuring a Device

**Dynamic Host Configuration Protocol (DHCP)** automatically provides network configuration information to a client.

DHCP uses a four-step exchange, remembered by the acronym **DORA**:

1. Discover
2. Offer
3. Request
4. Acknowledge

![DHCP DORA exchange](../images/dhcp-dora-and-arp.png)

*Figure 5.16 — Left: DHCP's four-step DORA exchange (Discover, Offer, Request, Acknowledge). Right: ARP finding the MAC address that belongs to an IP address on the local network.*

### 11.1 DORA explained

| Step | Message | What happens |
|---|---|---|
| 1 | DHCPDISCOVER | The client looks for a DHCP server |
| 2 | DHCPOFFER | A DHCP server offers configuration information |
| 3 | DHCPREQUEST | The client requests the offered configuration |
| 4 | DHCPACK | The server acknowledges and confirms the configuration |

### 11.2 What can DHCP provide?

Wi-Fi uses three frequency bands:
- client IP address;
- subnet mask;
- default gateway;
- DNS server IP address.

### 11.3 Why DHCP is useful

Without automatic configuration, an administrator or user would need to configure network settings manually on each device.

DHCP makes it easier to connect laptops, phones, printers, and other clients to a network.

```mermaid
sequenceDiagram
    participant C as Client
    participant S as DHCP Server
    C->>S: DHCPDISCOVER
    S-->>C: DHCPOFFER
    C->>S: DHCPREQUEST
    S-->>C: DHCPACK
    Note over C: Client applies the supplied network configuration
```

---

## 12. ARP — Finding a Local MAC Address

**Address Resolution Protocol (ARP)** helps an IPv4 device discover the MAC address associated with an IPv4 address on the local network.

Suppose a laptop knows the printer's IP address:

```text
192.168.1.20
```

But the laptop needs a destination MAC address to prepare the local Ethernet frame.

The laptop can broadcast an ARP request:

```text
Who has 192.168.1.20?
```

The device using that IPv4 address responds with its MAC address.

### 12.1 ARP sequence

1. The sender checks whether it already knows the destination's MAC address.
2. If the mapping is not available, it broadcasts an ARP request on the local network.
3. The device using the target IP address replies with its MAC address.
4. The sender can then prepare the local link-layer frame.

### 12.2 ARP in the local printing example

```text
Laptop:  192.168.1.10
Printer: 192.168.1.20

ARP request:
"Who has 192.168.1.20?"

ARP reply:
"192.168.1.20 is at DD:EE:FF:00:11:02"
```

ARP is part of the IPv4 local-link process described in this module.

---

## 13. DNS — Translating Domain Names into IP Addresses

The **Domain Name System (DNS)** translates domain names into information that network clients can use, commonly an IP address.

For example:

```text
www.example.com
        ↓ DNS lookup
93.184.216.34
```

DNS is often described as the Internet's phonebook.

### 13.1 DNS lookup hierarchy

When the answer is not cached, a DNS resolver consults several levels of the DNS hierarchy:

1. Root DNS servers (`.`)
2. Top-Level Domain (TLD) servers, such as `.org`
3. Authoritative name servers for the domain

![Iterative DNS resolver](../images/dns-lookup.png)

*Figure 5.17 — The laptop asks its DNS resolver, which asks the root, .com and example.com name servers. DNS returns the IP address, never the web page itself.*

### 13.2 DNS does not download the website

This distinction is essential:

- DNS looks up domain-related information, such as an IP address.
- The browser then uses network protocols to communicate with the destination service.
- The web server returns the page content through the relevant application and transport protocols.

DNS does **not** download the HTML page itself.

### 13.3 Simplified DNS lookup sequence

```mermaid
sequenceDiagram
    participant B as Browser / Client
    participant R as DNS Resolver
    participant Root as Root DNS
    participant TLD as TLD DNS
    participant Auth as Authoritative DNS
    B->>R: Resolve www.example.com
    R->>Root: Query for .com information
    Root-->>R: Refer to .com TLD servers
    R->>TLD: Query for example.com
    TLD-->>R: Refer to authoritative server
    R->>Auth: Query www.example.com
    Auth-->>R: Return address record
    R-->>B: Return resolved address
```

---

## 14. TCP vs. UDP — Two Transport Protocols

TCP and UDP are transport-layer protocols. They provide different communication services to applications.

## 14.1 TCP — Transmission Control Protocol

TCP is a connection-oriented, reliable delivery method: every segment is numbered, acknowledged and resent if it is lost.

Key characteristics:
- connection establishment using a three-way handshake;
- sequence information for transmitted data;
- ordered delivery of a byte stream;
- retransmission mechanisms for missing data;
- use by common web, email, and file-transfer applications.

### TCP three-way handshake

Before normal TCP data exchange, the endpoints establish a connection using:

1. SYN
2. SYN-ACK
3. ACK

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: SYN
    S-->>C: SYN-ACK
    C->>S: ACK
    Note over C,S: TCP connection established
    C->>S: Application data
    S-->>C: Acknowledgement / response
```

### 14.2 UDP — User Datagram Protocol

UDP is a fast, connectionless transport protocol: it sends datagrams without a handshake and without resending lost data.

Introductory characteristics:
- no TCP-style three-way connection handshake;
- low transport-level overhead;
- no built-in guarantee of delivery or ordering;
- commonly used for real-time audio/video, online gaming, and DNS queries.

### 14.3 TCP and UDP comparison

| Feature | TCP | UDP |
|---|---|---|
| Connection setup | Uses a three-way handshake | No TCP-style handshake |
| Delivery model | Reliable, ordered byte stream | Datagram delivery without built-in reliability or ordering |
| Retransmission | TCP provides retransmission mechanisms | No built-in UDP retransmission |
| Relative overhead | More transport control | Lower transport-level overhead |
| Example uses | Web, email, file downloads | Live calls, online gaming, DNS queries |

**Technical precision note:** UDP itself does not retransmit lost datagrams, but an application built on UDP can add its own reliability or recovery mechanisms. Similarly, TCP reliability is implemented by the transport protocol, not by the IP layer.

---

## 15. HTTP, HTTPS, and TLS

HTTP is an application-layer protocol used for web communication.

Examples of HTTP methods and response status codes include:

| HTTP example | Meaning |
|---|---|
| `GET` | Request a resource |
| `POST` | Submit data to a resource |
| `200 OK` | Request succeeded |
| `404 Not Found` | Requested resource was not found |

### 15.1 What is HTTPS?

**HTTPS** is HTTP communication protected by TLS.

TLS provides security mechanisms that include:
- encryption of data in transit;
- authentication of the server through certificate validation;
- integrity protection for transmitted data.

This module uses TLS 1.3, the current version of TLS, in its examples.

### 15.2 Simplified HTTPS communication flow

```mermaid
flowchart TD
    A["User enters an HTTPS URL"] --> B["DNS resolves the domain"]
    B --> C["Client connects to server"]
    C --> D["TLS handshake"]
    D --> E["Server certificate is checked"]
    E --> F["Secure session established"]
    F --> G["HTTP request sent inside TLS"]
    G --> H["HTTPS response returned"]
```

### 15.3 Why HTTPS matters

Without appropriate transport security, data sent over a network may be exposed to observation or modification by parties able to intercept the communication.

HTTPS protects web traffic in transit and helps the browser verify that it is communicating with the intended server identity.


### ✋ Checkpoint — Topic 11 (Case File B3)

Answer from memory first, then check the [Answer Key](#ak-05-t11).

1. Why is a MAC address alone not enough to deliver a packet to a website in another country?
2. What do the four letters of DORA stand for?
3. Why does a home router need NAT?

**Remember:**

- MAC = local delivery (switches); IP = end-to-end routing (routers). Ports pick the program.
- The subnet mask decides local vs. remote; remote traffic goes to the default gateway.
- DHCP gives your settings, ARP finds MACs, DNS finds IPs. TCP is reliable; UDP is fast.
- Each layer wraps the data in its own header (encapsulation).

---

# PART IV — TRACE COMPLETE NETWORK WORKFLOWS

## 16. Workflow A — Joining a Wi-Fi Network

A simplified sequence:

1. The device connects to a wireless access point.
2. DHCP provides IP configuration.
3. The device obtains an IP address, subnet mask, default gateway, and DNS server information.
4. The device can communicate with local devices and attempt to reach external networks.

```mermaid
flowchart TD
    A["Device joins Wi-Fi"] --> B["Connect to wireless access point"]
    B --> C["DHCP DORA exchange"]
    C --> D["Receive IP / mask / gateway / DNS"]
    D --> E["Device is configured for network communication"]
```

## 17. Workflow B — Printing to a Local Printer

Assume:
- laptop: `192.168.1.10/24`;
- printer: `192.168.1.20/24`.

A simplified flow:

1. The user selects Print.
2. The laptop identifies the printer as a local destination in the same subnet.
3. The laptop resolves the printer's local MAC address using ARP if needed.
4. The laptop sends local frames through the wireless access point and switching infrastructure.
5. The printer receives the print data.

The ISP connection is not required for this local path, provided the LAN and printer remain operational.

## 18. Workflow C — Opening a Website

A simplified sequence:

1. The user enters a domain name.
2. DNS resolves the domain to an IP address.
3. The device determines whether the destination is local or remote.
4. If remote, the device sends the frame to its default gateway.
5. Routers forward the IP packet across networks.
6. The client and server establish the required transport communication.
7. For HTTPS, TLS protects the HTTP communication.
8. The server returns the requested web content.

```mermaid
flowchart TD
    A["Enter www.example.com"] --> B["DNS lookup"]
    B --> C["Obtain destination IP"]
    C --> D{"Destination on local subnet?"}
    D -->|"Yes"| E["Resolve local MAC and send on LAN"]
    D -->|"No"| F["Send frame to default gateway"]
    F --> G["Routers forward packet"]
    E --> H["Reach destination service"]
    G --> H
    H --> I["Transport communication"]
    I --> J["TLS protection for HTTPS"]
    J --> K["HTTP request and response"]
    K --> L["Browser renders content"]
```

## 19. Workflow D — Diagnosing “The Internet Is Down”

A useful first step is to distinguish local network access from external Internet access.

| Test | What it helps establish |
|---|---|
| Can the device connect to Wi-Fi? | Wireless association is functioning |
| Does it have an IP address? | Network configuration may be available |
| Can it communicate with a local printer? | Local LAN communication may still work |
| Can it reach the default gateway? | Local path to the router may be working |
| Can it resolve a domain name? | DNS service may be working |
| Can it reach an external IP address? | External routing may be working |
| Can it open an HTTPS site? | Multiple network and application layers are functioning together |

A failed test does not automatically identify one faulty component. Use the sequence to narrow down where communication stops.

---

# PART V — LEARNING ACTIVITIES

These activities need only paper and a calculator. Answers are in the [Answer Key](#answer-key-module-05).

## 20. Activity A — Build the Encapsulation Stack

<sub>Answers: [Answer Key](#ak-05-h1)</sub>

**Goal:** see which header carries which address. **Time:** 10 minutes.

Byte requests `http://example.com/index.html` over Wi-Fi. Four pieces are involved: a **TCP segment**, a **Wi-Fi frame**, an **HTTP request** and an **IP packet**.

1. Put them in order from the innermost (created first) to the outermost (sent on the radio).
2. Next to each one, write the address or number its header adds: MAC addresses, IP addresses, port numbers, or none.
3. Which of the four is replaced at every router hop, and which stays the same from end to end?

## 21. Activity B — Transfer-Time Calculations

<sub>Answers: [Answer Key](#ak-05-h2)</sub>

**Goal:** convert bytes to bits and estimate download times. **Time:** 10 minutes.

\[
t = \frac{\text{file size in megabits}}{\text{bandwidth in megabits per second}}
\qquad 1 \text{ byte} = 8 \text{ bits}
\]

1. A **200 MB** file is downloaded over a **50 Mbps** connection. What is the ideal download time?
2. In practice, only **80 %** of the bandwidth is achieved (the throughput). How long does it take now?
3. A **2 GB** (2,000 MB) game update is downloaded at **85 Mbps**. About how many minutes does it take?

## 22. Activity C — Same Subnet or Default Gateway?

<sub>Answers: [Answer Key](#ak-05-h3)</sub>

**Goal:** make the local-or-remote decision your laptop makes for every packet. **Time:** 10 minutes.

Your laptop is `192.168.1.10` with mask `255.255.255.0` (`/24`). For each destination, write **local** (send directly through the switch) or **remote** (send to the default gateway):

1. `192.168.1.1`
2. `192.168.1.254`
3. `192.168.0.10`
4. `10.0.0.5`
5. `8.8.8.8`
6. **Challenge:** the mask is changed to `255.255.0.0` (`/16`). Which of destinations 1–5 are local now?

## 23. Activity D — Act Out DHCP's DORA

<sub>Answers: [Answer Key](#ak-05-h4)</sub>

**Goal:** remember the four DHCP messages and what each one does. **Time:** 10 minutes, groups of three.

One learner is a **new laptop**, one is the **DHCP server** (inside the router) and one is the **observer**. Write each message on a card: *Discover, Offer, Request, Acknowledge*. The laptop and server act out the exchange; the observer records, for each card: who sends it, to whom (one device or everyone), and what information it carries.

1. Why is the Discover message sent to everyone (broadcast)?
2. List four settings the laptop has at the end of the exchange.
3. The laptop shows the address `169.254.20.7`. What does this tell you?

## 24. Activity E — Match the Protocol to the Job

<sub>Answers: [Answer Key](#ak-05-h5)</sub>

**Goal:** know which helper protocol does what. **Time:** 5 minutes.

Match each protocol to one job.

| Protocol | Job |
|---|---|
| A. DHCP | 1. Finds the MAC address that belongs to a local IP address |
| B. ARP | 2. Turns a domain name into an IP address |
| C. DNS | 3. Gives a new device its IP address, mask, gateway and DNS server |
| D. TCP | 4. Encrypts web traffic and proves the server's identity |
| E. UDP | 5. Delivers data reliably and in order, resending anything lost |
| F. TLS | 6. Sends data quickly with no handshake and no resending |

---

# PART VI — REVIEW AND ASSESSMENT

## 25. Knowledge Check

<sub>Answers: [Answer Key](#ak-05-h6)</sub>

1. Why can a computer still print to a local printer when the ISP fiber connection is cut?
2. What is packet switching?
3. What is the difference between a packet and a frame?
4. What does encapsulation mean?
5. Why might packets arrive out of order?
6. What is the difference between bandwidth and latency?
7. What is throughput?
8. What is the difference between a PAN and a LAN?
9. Name five common network topologies.
10. How does client–server differ from peer-to-peer?
11. What is the purpose of a NIC?
12. What does a wireless access point do?
13. How does a switch use a MAC address table?
14. What is the main job of a router?
15. What is the difference between copper, fiber, and Wi-Fi transmission?
16. What is the purpose of an IP address?
17. What is the purpose of a MAC address?
18. What is the purpose of DNS?
19. What does DHCP provide?
20. What does DORA stand for?
21. What is the purpose of ARP?
22. What is the difference between IPv4 and IPv6 address widths?
23. What does a `/24` subnet mask represent in the example?
24. When does a device send traffic to its default gateway?
25. What is the TCP three-way handshake?
26. What is the difference between TCP and UDP?
27. What does TLS add to HTTPS?
28. Why does DNS not download the HTML page?

## 26. Scenario-Based Exercises

### Exercise A — The office printer still works

An office loses its ISP fiber connection. Employees cannot open external websites, but they can still print to a nearby Wi-Fi printer.

**Questions:**
- Which network is still functioning?
- Which devices are likely involved in the local path?
- Why is the external ISP link not needed for this print job?

> ✅ **Check your answer** in the [Answer Key](#ak-05-x1) after you have tried.

### Exercise B — A large file downloads slowly

A user has a connection advertised at 1 Gbps but observes much lower file-transfer throughput.

**Questions:**
- Are bandwidth and throughput the same?
- What factors could reduce actual throughput?
- Why should the user check the complete path rather than only the ISP speed?

> ✅ **Check your answer** in the [Answer Key](#ak-05-x2) after you have tried.

### Exercise C — Same subnet or remote network?

A laptop has `192.168.1.10` with mask `255.255.255.0`.

Classify the following destinations:

1. `192.168.1.20`
2. `192.168.1.200`
3. `192.168.2.20`
4. `93.184.216.34`

> ✅ **Check your answer** in the [Answer Key](#ak-05-x3) after you have tried.

### Exercise D — A device joins Wi-Fi

A new laptop connects to a wireless access point but has no manually configured IP address.

**Questions:**
- Which protocol can provide its configuration?
- What are the four DORA messages?
- Which configuration details can the device receive?

> ✅ **Check your answer** in the [Answer Key](#ak-05-x4) after you have tried.

### Exercise E — The browser cannot find a website

A user enters `www.example.com`, but the browser reports a name-resolution problem.

**Questions:**
- Which protocol should be investigated?
- Does DNS download the page?
- What happens after the name is resolved?

> ✅ **Check your answer** in the [Answer Key](#ak-05-x5) after you have tried.

### Exercise F — A video call has high delay

A user has a fast connection but experiences delayed responses during a live call.

**Questions:**
- Which measure should be examined besides bandwidth?
- What is RTT?
- Why can a high-latency connection feel slow even when bandwidth is high?

> ✅ **Check your answer** in the [Answer Key](#ak-05-x6) after you have tried.

### Exercise G — Choose the transport protocol

A developer is comparing TCP and UDP for an application.

**Questions:**
- Which protocol provides a reliable, ordered byte stream?
- Which protocol avoids the TCP-style three-way handshake?
- Why might an application choose UDP?

> ✅ **Check your answer** in the [Answer Key](#ak-05-x7) after you have tried.

---

## 27. ⭐ Practical Troubleshooting Checklist

> ⭐ **Going further (optional).** This section goes beyond the beginner core. Skip it on a first reading: it is not needed for the checkpoints, the Study Guide or the Test Bank.

| Symptom | First areas to investigate |
|---|---|
| Wi-Fi connected but no Internet | IP configuration, default gateway, ISP connection, DNS |
| Local printer unavailable | Wi-Fi association, printer IP, subnet, ARP, access point, switch |
| External sites fail but local devices work | Router WAN connection, ISP, external routing, DNS |
| Domain name does not resolve | DNS server configuration and resolver availability |
| Slow large-file transfer | Actual throughput, bandwidth, congestion, retransmissions, source/destination capacity |
| Online game feels delayed | Latency, RTT, route quality, congestion |
| Device has no usable IP configuration | DHCP availability and client configuration |
| Wired connection unavailable | NIC, cable, switch port, link status |
| Wi-Fi coverage is weak | Access-point placement, radio band, walls, interference |
| HTTPS site reports a security error | Certificate validation, system time, TLS configuration, server identity |

---

## 28. Final Summary

| Concept | Key point |
|---|---|
| LAN | Local network connecting devices in a limited area |
| Internet | Global network of interconnected networks |
| Packet switching | Divides communication into smaller units |
| Packet | Layer 3 network unit |
| Frame | Layer 2 link unit |
| Encapsulation | Adding protocol information as data moves through layers |
| Bandwidth | Link capacity |
| Latency | Communication delay |
| RTT / Ping | Round-trip delay |
| Throughput | Actual delivered data rate |
| PAN | Personal Area Network |
| LAN / WLAN | Local / Wireless Local Area Network |
| MAN | Metropolitan Area Network |
| WAN | Wide Area Network |
| Star topology | Devices connect through a central device |
| Mesh topology | Multiple paths connect network nodes |
| Client–Server | Clients request services from servers |
| P2P | Peers share resources directly |
| NIC | Network Interface Card |
| WAP | Wireless Access Point |
| Switch | Forwards local frames using MAC address information |
| Router | Forwards packets between IP networks |
| Copper Ethernet | Electrical signaling over twisted-pair cable |
| Fiber | Optical signaling through fiber |
| Wi-Fi | Wireless radio communication |
| Domain name | Human-readable name resolved through DNS |
| IP address | Network-layer address |
| MAC address | Link-layer address |
| IPv4 | 32-bit IP addressing |
| IPv6 | 128-bit IP addressing |
| Subnet mask | Identifies network and host portions of an IPv4 address |
| NAT | Network Address Translation |
| DHCP | Automatically supplies network configuration |
| DORA | Discover, Offer, Request, Acknowledge |
| ARP | Resolves an IPv4 address to a local MAC address |
| DNS | Resolves domain names to network information |
| TCP | Reliable, ordered transport byte stream |
| UDP | Connectionless datagram transport |
| HTTP | Application protocol for web communication |
| HTTPS | HTTP protected by TLS |
| TLS | Provides encryption, integrity, and authentication mechanisms |

---

<a id="answer-key-module-05"></a>

## ✅ Answer Key — Module 05

Try every question, prediction and activity **before** you look here. If your answer differs, reread the section the answer points to.

### A. Predictions and checkpoints

<a id="ak-05-t9"></a>

#### Topic 9 · Case File B1 — prediction and checkpoint

**Prediction (B1).** **8 seconds** in the best case: 100 MB = 800 megabits, and 800 ÷ 100 = 8.

**Checkpoint (B1).** 1. Any two: links are shared fairly; traffic can be rerouted around failures; only lost packets are resent. 2. **Low latency.** A game sends small updates constantly, so the delay matters more than capacity. 3. **No.** Email is a different Internet service (it uses protocols such as SMTP and IMAP), although you may read it in a web browser.

<a id="ak-05-t10"></a>

#### Topic 10 · Case File B2 — prediction and checkpoint

**Prediction (B2).** The **router** decides whether a packet leaves the LAN. Devices compare the destination with their own network using the subnet mask (B3); traffic for another network is sent to the router (default gateway).

**Checkpoint (B2).** 1. A switch forwards frames between devices on the same LAN using MAC addresses; a router forwards packets between different networks using IP addresses. 2. Light in glass loses very little strength over distance and is not affected by electrical interference. 3. Any two of: the router, the modem/ISP link, or DNS settings. (DNS is a service rather than a device; B3.)

<a id="ak-05-t11"></a>

#### Topic 11 · Case File B3 — prediction and checkpoint

**Prediction (B3).** (a) `192.168.1.20` is **local**: same network part 192.168.1. (b) `93.184.216.34` is **remote**, so it goes to the router.

**Checkpoint (B3).** 1. MAC addresses are only used on the local link; routers between networks forward by IP address, and the MAC address changes at every hop (B4). 2. Discover, Offer, Request, Acknowledge. 3. Because many private devices must share one public IPv4 address, and private addresses cannot be used on the public Internet.

### B. Activities, labs and exercises

<a id="ak-05-x1"></a>

#### Exercise A — The office printer still works

The LAN may remain operational. The laptop can send traffic through the wireless access point and switching infrastructure to the printer without routing the print job through the Internet.

<a id="ak-05-x2"></a>

#### Exercise B — A large file downloads slowly

Advertised bandwidth is link capacity; throughput is actual delivery rate. Protocol overhead, congestion, retransmissions, server capacity, and other path limitations can reduce throughput.

<a id="ak-05-x3"></a>

#### Exercise C — Same subnet or remote network?

The first two are in the same `192.168.1.0/24` subnet. The third and fourth are outside that subnet and require routing through the default gateway.

<a id="ak-05-x4"></a>

#### Exercise D — A device joins Wi-Fi

DHCP can supply an IP address, subnet mask, default gateway, and DNS server information through Discover, Offer, Request, and Acknowledge.

<a id="ak-05-x5"></a>

#### Exercise E — The browser cannot find a website

DNS resolves the domain name. The browser then uses the returned address to communicate with the destination service; DNS does not retrieve the HTML page.

<a id="ak-05-x6"></a>

#### Exercise F — A video call has high delay

Latency and RTT should be examined. High delay can make interactive communication feel unresponsive even when the link has substantial capacity.

<a id="ak-05-x7"></a>

#### Exercise G — Choose the transport protocol

TCP provides reliable ordered byte-stream service. UDP has lower transport-level overhead and does not use the TCP-style handshake, making it useful for applications that prioritize timeliness or implement their own recovery logic.

<a id="ak-05-h1"></a>

#### Activity A — Build the encapsulation stack

1. **HTTP request → TCP segment → IP packet → Wi-Fi frame.** (For HTTPS, a TLS record sits between HTTP and TCP.) 2. HTTP request: none (it holds the request `GET /index.html`); TCP segment: **port numbers** (for example 54122 → 80); IP packet: **IP addresses** (192.168.1.10 → 93.184.216.34); Wi-Fi frame: **MAC addresses** (laptop → router). 3. The **frame** is replaced at every hop, because MAC addresses only work on one local link. The **IP packet** keeps the same source and destination IP addresses from end to end (except where NAT rewrites the source address at the home router).

<a id="ak-05-h2"></a>

#### Activity B — Transfer-time calculations

1. 200 × 8 = 1,600 Mb; 1,600 ÷ 50 = **32 s** (the same example as slides 41–42). 2. 80 % of 50 Mbps = 40 Mbps; 1,600 ÷ 40 = **40 s**. 3. 2,000 × 8 = 16,000 Mb; 16,000 ÷ 85 ≈ 188 s ≈ **3 minutes**.

<a id="ak-05-h3"></a>

#### Activity C — Same subnet or default gateway?

With `/24` the first three numbers must match 192.168.1: 1. **local** 2. **local** 3. **remote** (192.168.**0**) 4. **remote** 5. **remote**. 6. With `/16` only the first two numbers must match 192.168, so destinations **1, 2 and 3** are local; 4 and 5 are still remote.

<a id="ak-05-h4"></a>

#### Activity D — Act out DHCP's DORA

Discover: laptop → everyone (broadcast); Offer: server → laptop, proposes an address; Request: laptop → everyone, "I accept this offer"; Acknowledge: server → laptop, confirms the address and settings. 1. The laptop has no IP address yet and does not know where the DHCP server is. 2. IP address, subnet mask, default gateway, DNS server (and a lease time). 3. It is a **link-local** (self-assigned) address: the laptop did not get an answer from a DHCP server, so it cannot reach other networks.

<a id="ak-05-h5"></a>

#### Activity E — Match the protocol to the job

A–3, B–1, C–2, D–5, E–6, F–4.

### C. Knowledge Check

<a id="ak-05-h6"></a>

#### Knowledge Check (questions 1–28)

1. The print job stays inside the LAN (laptop → access point → switch → printer). It never needs the router's Internet link.
2. Dividing data into small packets that are sent separately and can share links with other traffic.
3. A packet is the network-layer unit with IP addresses that travels end to end; a frame is the link-layer unit with MAC addresses that carries the packet across one local link.
4. Each layer wraps the data from the layer above with its own header (and sometimes a trailer), like envelopes inside envelopes.
5. Packets can take different routes or wait in different queues; TCP uses sequence numbers to put them back in order.
6. Bandwidth is how much data a link can carry per second; latency is how long one piece of data takes to arrive.
7. The data rate actually delivered, which is usually lower than the bandwidth.
8. A PAN connects one person's devices within a few metres (Bluetooth earbuds); a LAN connects devices in a home, classroom or office.
9. Star, mesh, bus, ring and tree.
10. In client–server, clients request services from a central server; in peer-to-peer, devices share resources directly with each other.
11. It connects the device to the network (wired or wireless) and has the device's MAC address.
12. It connects wireless devices to the wired LAN by turning radio signals into frames and back.
13. It learns which MAC address is reached through which port from the source addresses of incoming frames, then forwards each frame only to the port of its destination MAC address.
14. Forwarding packets between different IP networks, for example from the home LAN to the ISP.
15. Copper carries electrical signals (cheap, up to about 100 m); fibre carries light (very fast, long distances, immune to electrical interference); Wi-Fi uses radio waves (no cable, but shorter range and shared, interference-prone air).
16. To identify a device's network location so packets can be routed to it across networks.
17. To identify a network interface on the local link, so frames are delivered to the right device.
18. To translate domain names (such as example.com) into IP addresses.
19. An IP address, subnet mask, default gateway and DNS server address, for a limited lease time.
20. Discover, Offer, Request, Acknowledge.
21. To find the MAC address that belongs to an IPv4 address on the local network.
22. IPv4 addresses are 32 bits; IPv6 addresses are 128 bits.
23. That the first 24 bits (the first three numbers, for example 192.168.1) are the network part, and the last 8 bits identify the device.
24. When the destination IP address is not in its own subnet.
25. SYN, SYN-ACK, ACK: three messages that open a TCP connection and agree on starting sequence numbers.
26. TCP is connection-oriented and reliable (ordered, acknowledged, resent if lost); UDP is connectionless and faster but does not resend lost data.
27. Encryption (others cannot read the data), integrity (changes are detected) and server authentication through its certificate.
28. DNS only returns an address. The page is requested later from the web server by HTTP(S).


---

## 29. Glossary

| Term | Definition |
|---|---|
| ARP | Address Resolution Protocol; resolves IPv4-to-MAC mappings on a local network |
| Bandwidth | The capacity of a communication link |
| Client | A device or program that requests a service |
| DNS | Domain Name System; resolves domain names |
| DHCP | Dynamic Host Configuration Protocol; supplies network configuration |
| Encapsulation | Wrapping data with protocol headers as it moves through network layers |
| Ethernet | A common wired LAN technology |
| Frame | Link-layer data unit |
| Gateway | A device that forwards traffic from one network toward another |
| IP address | Logical network-layer address |
| LAN | Local Area Network |
| Latency | Time delay in communication |
| MAC address | Link-layer hardware address |
| MAN | Metropolitan Area Network |
| Mesh | Topology with multiple interconnections |
| NAT | Network Address Translation |
| NIC | Network Interface Card |
| Packet | Network-layer data unit |
| PAN | Personal Area Network |
| P2P | Peer-to-peer architecture |
| Router | Device that forwards packets between IP networks |
| RTT | Round-Trip Time |
| Subnet mask | IPv4 mask identifying network and host portions |
| Switch | Layer 2 device that forwards frames using MAC information |
| TCP | Transmission Control Protocol |
| Throughput | Actual data-delivery rate |
| TLS | Transport Layer Security |
| UDP | User Datagram Protocol |
| WAN | Wide Area Network |
| WAP | Wireless Access Point |
| WLAN | Wireless Local Area Network |

---

## 30. References and Further Reading

### Standards and technical references

1. Cisco. [Networking Basics](https://www.cisco.com/site/us/en/learn/topics/small-business/networking-basics.html). Introductory networking concepts and LAN fundamentals.
2. IETF. [RFC 1918 — Address Allocation for Private Internets](https://www.rfc-editor.org/rfc/rfc1918). Private IPv4 address ranges.
3. IETF. [RFC 2131 — Dynamic Host Configuration Protocol](https://www.rfc-editor.org/rfc/rfc2131). DHCP behavior and message exchange.
4. IETF. [RFC 826 — An Ethernet Address Resolution Protocol](https://www.rfc-editor.org/rfc/rfc826). ARP.
5. IETF. [RFC 1034 — Domain Names: Concepts and Facilities](https://www.rfc-editor.org/rfc/rfc1034). DNS architecture and concepts.
6. IETF. [RFC 9110 — HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110). HTTP methods, semantics, and status codes.
7. IETF. [RFC 8446 — The Transport Layer Security (TLS) Protocol Version 1.3](https://www.rfc-editor.org/rfc/rfc8446). TLS 1.3 protocol.
8. Cloudflare. [What is a DNS server?](https://www.cloudflare.com/learning/dns/what-is-a-dns-server/). Introductory DNS explanation.

### Image credits

All images in this module are stored in [`content/images/`](../images/) and were made by Team Whoisosy for *The Chronicles of Lab 404*: watercolour illustrations, diagrams, terminal screenshots and realistic 3D renders made with the free software Blender. AI image tools assisted with some illustrations, as recorded in our project log. The 3D renders show what real hardware looks like, but they are models, not photographs of specific products. In Stage 2 this module hot-linked images from external websites; in Stage 3 they were replaced with our own files so that the module works offline and contains only material we may redistribute.

| Figure | Shows | File |
|---|---|---|
| 5.1 | The Lab 404 classroom LAN. A print job (laptop → access point → switch → printer) stays in… | `classroom-lan.png` |
| 5.2 | A home wireless router (realistic 3D render): a router, a small switch and a Wi-Fi access… | `home-router-render.jpg` |
| 5.3 | Packet switching: the packets of one file may take different routes and are put back in or… | `packet-switching.png` |
| 5.4 | Encapsulation as nesting dolls: the Ethernet/Wi-Fi frame wraps the IP packet, which wraps… | `encapsulation-layers.png` |
| 5.5 | A wide motorway (high bandwidth) can still mean a long journey (high latency). A narrow br… | `motorway-bandwidth-latency.jpg` |
| 5.6 | Bandwidth (how wide the road is), latency (how long the trip takes) and throughput (how mu… | `bandwidth-latency-throughput.png` |
| 5.7 | Left: network scales from PAN to WAN. Right: a star topology (every device connects to a c… | `network-scales-topologies.png` |
| 5.8 | Inside one consumer "Wi-Fi router": (1) a wireless access point, (2) a small switch with L… | `inside-wifi-router.png` |
| 5.9 | The three devices inside a home "Wi-Fi router": an access point (radio), a switch (local c… | `ap-switch-router.png` |
| 5.10 | A wireless access point on a ceiling (realistic 3D render). It turns radio signals from la… | `access-point-render.jpg` |
| 5.11 | A 24-port network switch (realistic 3D render). Each cable goes to one device or wall sock… | `network-switch-render.jpg` |
| 5.12 | The local printing path: laptop → access point → switch → printer. The router and the Inte… | `lan-printing-path.png` |
| 5.13 | Optical fibre (realistic 3D render). Glass fibres as thin as a hair carry data as pulses o… | `optical-fibre-render.jpg` |
| 5.14 | Three identities: the domain name is like a contact name, the IP address like a street add… | `name-ip-mac-analogy.png` |
| 5.15 | Comparing 192.168.1.10 and 192.168.1.20 with mask 255.255.255.0: the network parts match,… | `subnet-mask-check.png` |
| 5.16 | Left: DHCP's four-step DORA exchange (Discover, Offer, Request, Acknowledge). Right: ARP f… | `dhcp-dora-and-arp.png` |
| 5.17 | The laptop asks its DNS resolver, which asks the root, .com and example.com name servers… | `dns-lookup.png` |

> **Final thought:** Networking is a coordinated process. Applications create data, protocols add the information needed for delivery, devices forward frames and packets, and transmission media carry signals between systems. Domain names, IP addresses, MAC addresses, DHCP, ARP, DNS, TCP, UDP, and HTTPS each solve a different part of the communication problem.
