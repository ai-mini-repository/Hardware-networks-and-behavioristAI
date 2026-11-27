# 🧪 The Chronicles of Lab 404: Hardware, Networks & Behaviorist AI

### Start here: module overview, learners, outcomes and reading order

> **Team Whoisosy · Final Markdown content, Stage 3 (version 3.0, November 2026)**
> This folder is the complete, checked Markdown source for our learning module. Our Study Guide and Test Bank, PPT slides and four video tutorials were all built from it.

<p align="center"><img src="images/cast-ada.png" alt="Dr. Ada Lin" width="120"> <img src="images/cast-byte.png" alt="Byte" width="120"> <img src="images/cast-ping.png" alt="Inspector Ping" width="120"></p>

*The Lab 404 team, from left: Dr. Ada Lin, Byte and Inspector Ping. The same characters appear in all our resources.*

---

## 1. What this module is about

Every day you save files, join Wi-Fi and hear about "AI that learns". This module explains what is really happening underneath, in three connected parts:

| Part | Question it answers | Modules |
|---|---|---|
| **A · Hardware** | How do bits, chips and firmware turn electricity into a working computer? | 01–04 |
| **B · Networks** | How does a message travel from your laptop to a website and back, and who checks it at the gate? | 05–06 |
| **C · Behaviorist AI** | How can a program learn good behaviour from rewards and penalties, and how can that go wrong? | 07–08 |

The parts build on each other. Part B uses ideas from Part A (binary, addresses, RAM). Part C puts a learning program on top of the machine and the network.

## 2. Who it is for

| | |
|---|---|
| **Intended learners** | Complete beginners, for example first-year university students outside computer science, who can use a computer, save a file and browse the web. |
| **Prerequisites** | None beyond basic arithmetic (adding, multiplying, simple fractions and decimals). No programming, electronics, networking or AI experience is assumed. Every technical term is explained when it first appears and collected in each module's glossary. |
| **Helpful to have** | A laptop (Windows, macOS or Linux) with a web browser, a calculator, paper and pencil. Every activity that uses a computer also has an offline or paper version. |
| **Total time** | About 28 hours for the core route; about 40 hours including all optional ⭐ *Going further* sections. |

## 3. Learning outcomes

By the end of the module you should be able to:

1. **Explain how a computer represents information:** convert between binary, decimal and hexadecimal, and describe how text, images and sound become bits. *(Topics 1–2)*
2. **Trace what the hardware does** when a computer starts up, opens an application and saves a file, naming the jobs of the CPU, RAM, storage, firmware and buses. *(Topics 3–8)*
3. **Follow a packet** from a laptop to a website and back, explaining the jobs of switches, routers, IP and MAC addresses, DHCP, DNS, TCP and TLS. *(Topics 9–12)*
4. **Read firewall rules** and describe a network problem with evidence instead of guessing, without changing shared equipment. *(Topics 13–15)*
5. **Describe how a behaviorist AI agent learns** from rewards and penalties, and calculate a Q-learning update by hand. *(Topics 16–18)*
6. **Judge reward designs and claims about AI:** explain reward hacking, compare rule-based and learning agents, and separate facts from myths. *(Topics 19–21)*

These are the same six goals as in our Study Guide. Each module lists more detailed objectives at its start.

## 4. Recommended reading order

Read the modules in order. If you are short of time, follow the **core route**: skip every section marked ⭐ *Going further*. The core route covers everything in the Study Guide, the slides and the Test Bank.

| # | Module file | Topics | Core time | Study Guide Case Files |
|---|---|---|---|---|
| 01 | [Number Systems and Data Representation](modules/01_Number_Systems_and_Data_Representation.md) | 1 Number systems · 2 Digital data | 3 h | A1–A2 |
| 02 | [Core Components and the Memory Hierarchy](modules/02_Core_Components_and_Memory_Hierarchy.md) | 3 Core components and the Von Neumann model · 4 RAM vs. storage | 3.5 h | A3–A4 |
| 03 | [Startup and Application Execution](modules/03_Startup_and_Application_Execution.md) | 5 Power-on to sign-in · 6 Program file to running process | 3.5 h | A5–A6 |
| 04 | [Buses, Interrupts, DMA and Hardware Labs](modules/04_Buses_Interrupts_DMA_and_Hardware_Labs.md) | 7 Buses, interrupts and DMA · 8 Hardware labs | 3 h | A7–A8 |
| 05 | [Network Fundamentals, Devices and Protocols](modules/05_Network_Fundamentals_Devices_and_Protocols.md) | 9 Fundamentals · 10 Devices and media · 11 Addresses and protocols | 4 h | B1–B3 |
| 06 | [Web Journey, Firewalls and Safe Network Labs](modules/06_Web_Journey_Firewalls_and_Safe_Network_Labs.md) | 12 Web journey · 13 Firewalls · 14 Safe troubleshooting · 15 Network labs | 4 h | B4–B7 |
| 07 | [Behaviorist AI, MDPs and Q-Learning](modules/07_Behaviorist_AI_MDP_and_Q_Learning.md) | 16 Behaviorist AI · 17 Agent–environment loop and MDPs · 18 Q-learning | 4 h | C1–C3 |
| 08 | [Reward Design, Agents and AI Myths](modules/08_Reward_Design_Agents_and_AI_Myths.md) | 19 Reward design · 20 Rule-based vs. learning agents · 21 Applications, limits and myths | 3.5 h | C4–C7 |

**Optional supplement:** [Exploration vs. exploitation](supplements/exploration-vs-exploitation.md), a short extra reading for Topic 18.

## 5. How every module is designed

Stage 2 feedback told us the content "lacks learning design and feels like just listing of things". In Stage 3 every module follows the same learning cycle:

| Step | What you see | Why |
|---|---|---|
| 🚦 **Start here** | Time, prerequisites, what you need, matching slides/video/Test Bank items, and a clickable learning path | You know where you are going before you start |
| 🧪 **Story** | A short Lab 404 case at the start of each topic | A concrete problem makes the theory worth learning |
| ✍️ **Predict** | A question to answer *before* reading | Making a guess first shows you what you still need to learn |
| 📖 **Learn** | Explanations, figures and worked examples | Small steps, real images, every term defined |
| ✋ **Do** | Checkpoints, activities and labs (paper, calculator, browser or offline simulator) | You learn by doing, not only by reading |
| ✅ **Check** | An Answer Key at the end of each module, linked from every question | Answers are not shown directly under the questions, so you try first |

**Core vs. optional.** Sections marked ⭐ *Going further (optional)* go beyond the beginner level, for example floating-point formats, interrupt controllers, network boot, Bellman equations or RLHF. They are complete and checked, but you can skip them.

**Safety.** You never need to open a computer, change firmware settings, or change a shared network. Network labs use read-only commands on your own laptop, or paper cases.

## 6. Numbering used in this module

- **Topics** are numbered 1–21 across the whole module, in order (Module 01 = Topics 1–2, …, Module 08 = Topics 19–21).
- **Sections** (`## 1.`, `## 2.`, …) restart at 1 in each module file.
- **Labs** are numbered by topic: *Lab 8.1* is the first lab of Topic 8 (in Module 04).
- **Figures** are numbered by module: *Figure 4.3* is the third figure in Module 04.
- **Case Files** (A1–C8, D1) are the chapters of our Study Guide. Each topic names its matching Case File.

Our checking script, [`tools/check_content.py`](../tools/check_content.py), confirms that there are no gaps or jumps in these numbers.

## 7. Using the module with our other resources

The underlying ideas, definitions, worked examples and answers are the same in all our resources; each resource presents them in its own way.

| Resource | What it is for | How it connects to this module |
|---|---|---|
| **Study Guide** (*Lab 404 Field Book*, PDF) | Independent learning: 23 Case Files plus a final Casebook, with stories, labs and debriefs | One Case File per topic (see the table above); shorter than the modules |
| **Test Bank** (Word/PDF) | 30 true/false, 30 multiple-choice and 12 open-ended questions with an answer key | Each question is tagged with its Case File, for example `[A4]` |
| **PPT slides** (81 slides) | Classroom teaching with click-by-click animations and quick activities | Each module's *Start here* table lists its slide numbers |
| **Video tutorials** (4 cartoon episodes) | Explain and demonstrate: *Byte's First Word*, *The Stutter*, *The Great Packet Race*, *Maze Day* | Each module's *Start here* table lists the matching video and time range |

The full topic-by-topic mapping, including topics *not* selected for a medium, is in [`docs/resource-mapping.md`](../docs/resource-mapping.md).

## 8. Scope: what is complete and what is not included

**Complete in this version:** all 21 topics, each with a story, a prediction, explanations, figures, worked examples, activities, a checkpoint and checked answers.

**Not included (possible future extensions, not part of the assessed scope):**

- IPv6 configuration labs and wireless security (WPA3) in depth;
- deep reinforcement learning in practice (training neural-network agents);
- the Study Guide's cross-topic Casebook (Case File D1) and AI Lab Day (C8, with Prolog, ELIZA and TensorFlow Playground), which exist only in the Study Guide.

## 9. References and attribution

Each module ends with its own references and image credits. All images in [`images/`](images/) were made by Team Whoisosy (illustrations, diagrams, terminal screenshots and realistic 3D renders made with Blender). AI tools assisted with drafting, checking and some images; this use is recorded in our project log.
