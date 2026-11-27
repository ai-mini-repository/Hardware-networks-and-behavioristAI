# The Chronicles of Lab 404: Hardware, Networks & Behaviorist AI

**Team Whoisosy · Final Markdown content and repository · Version 3.0 (Stage 3 final, November 2026)**

This repository holds the shared Markdown source for our learning module on **computer hardware, computer networks and behaviorist AI**, written for complete beginners. Our Study Guide and Test Bank, PPT slides and video tutorials were all built from this content. When an error is found in any resource, we correct it here and then in every affected resource.

> **Start here:** [`content/00_Start_Here_Module_Overview.md`](content/00_Start_Here_Module_Overview.md)

## Team

| Member | GitHub username |
|---|---|
| Sat Aruzhan | [Sataruzhan](https://github.com/Sataruzhan) |
| Richie Maynard (蔡宗震) | [richie-maynard](https://github.com/richie-maynard) |
| Weizel Aurelius (陈魏泽) | [weizelaurelius](https://github.com/weizelaurelius) |
| Seitenaly Akerke | [akerkeseyt](https://github.com/akerkeseyt) |
| Raul Mammadzada | [verrby](https://github.com/verrby) |
| Atantayev Sultan | [Sultan456-oss](https://github.com/Sultan456-oss) |
| Pernebay Akhmet | [ahmetpernebai](https://github.com/ahmetpernebai) |

Selected module: **Hardware, Networks, and Behaviorist AI** (course *AI and Computational Science*, BIT, 2026–2027 autumn semester).

## Purpose, learners and goals

- **Purpose:** a complete, checked foundation for our Study Guide and Test Bank, PPT slides and video tutorials.
- **Intended learners:** complete beginners who can use a computer and a web browser. No programming, electronics, networking or AI experience is needed.
- **Learning goals:** by the end, learners can (1) explain how a computer represents information, (2) trace what the hardware does when a computer starts, runs a program and saves a file, (3) follow a packet from a laptop to a website, (4) read firewall rules and describe a network problem with evidence, (5) explain how an agent learns from rewards and calculate a Q-learning update, and (6) judge reward designs and claims about AI. Details are in the overview.

## Recommended reading order

1. [`content/00_Start_Here_Module_Overview.md`](content/00_Start_Here_Module_Overview.md): learners, outcomes, design, numbering, scope.
2. The eight modules in order (Topics 1–21). Each module begins with a *Start here* block and ends with an *Answer Key*:

| Part | Module | Topics |
|---|---|---|
| A · Hardware | [01 Number Systems and Data Representation](content/modules/01_Number_Systems_and_Data_Representation.md) | 1–2 |
| | [02 Core Components and the Memory Hierarchy](content/modules/02_Core_Components_and_Memory_Hierarchy.md) | 3–4 |
| | [03 Startup and Application Execution](content/modules/03_Startup_and_Application_Execution.md) | 5–6 |
| | [04 Buses, Interrupts, DMA and Hardware Labs](content/modules/04_Buses_Interrupts_DMA_and_Hardware_Labs.md) | 7–8 |
| B · Networks | [05 Network Fundamentals, Devices and Protocols](content/modules/05_Network_Fundamentals_Devices_and_Protocols.md) | 9–11 |
| | [06 Web Journey, Firewalls and Safe Network Labs](content/modules/06_Web_Journey_Firewalls_and_Safe_Network_Labs.md) | 12–15 |
| C · Behaviorist AI | [07 Behaviorist AI, MDPs and Q-Learning](content/modules/07_Behaviorist_AI_MDP_and_Q_Learning.md) | 16–18 |
| | [08 Reward Design, Agents and AI Myths](content/modules/08_Reward_Design_Agents_and_AI_Myths.md) | 19–21 |

3. Optional: [`content/supplements/exploration-vs-exploitation.md`](content/supplements/exploration-vs-exploitation.md).

Short of time? Skip every section marked ⭐ *Going further*: the remaining **core route** covers everything in the Study Guide, slides and Test Bank.

## Folder structure

```text
.
├── README.md                     ← you are here
├── content/                      ← the learning content (Markdown)
│   ├── 00_Start_Here_Module_Overview.md
│   ├── modules/                  ← Modules 01–08, one file per module
│   ├── supplements/              ← optional extra reading
│   └── images/                   ← every image used by the content (all made by the team)
├── activities/                   ← offline files used by the activities (LMC simulator, Q-learning demo)
├── docs/
│   ├── resource-mapping.md       ← where each topic is used in the guide, test bank, slides and videos
│   ├── final-revision-summary.md ← what changed in Stage 3 and why
│   └── process-records/          ← research fact-check and AI-use record from Stage 2
└── tools/
    ├── check_content.py          ← checks links, images, anchors, numbering, placeholders
    ├── build_pdf.py              ← renders all content into one PDF
    └── pdf/                      ← print style, fonts and an offline copy of Mermaid for the PDF
```

## Where to find things

| You are looking for | Location |
|---|---|
| Learning content | `content/00_Start_Here_Module_Overview.md`, `content/modules/` |
| Images (figures, 3D renders, screenshots) | `content/images/`, linked with relative paths such as `../images/cpu-render.jpg` |
| Activity files | `activities/` (see [`activities/README.md`](activities/README.md)) |
| Answers | the *Answer Key* section at the end of each module |
| Links to slides, videos and Test Bank items | the *Start here* block of each module and [`docs/resource-mapping.md`](docs/resource-mapping.md) |
| What changed since Stage 2 | [`docs/final-revision-summary.md`](docs/final-revision-summary.md) and the Git history |

**Learning resources outside this repository.** The Study Guide and Test Bank, the PPT slides and the four video tutorials are submitted under their own assignments (`Whoisosy_Stage3_FinalStudyGuide_TestBank.zip`, `Whoisosy_Stage3_FinalPPT.zip`, and the Final Video Tutorials assignment). The videos are not stored on GitHub because of their size.

## How to open and run the materials

- **Read online:** GitHub shows every `.md` file with its images, tables, formulas and diagrams. Use the links above.
- **Read offline:** download the repository (*Code → Download ZIP*) and open the `.md` files in any Markdown viewer (for example VS Code's preview, Typora or Obsidian). All images are local; no Internet connection is needed. Our submitted PDF copy contains the same content.
- **Activities:** open `activities/lmc.html` or `activities/qlearn.html` by double-clicking them (any modern browser, offline). The Python versions need Python 3 only: `python3 activities/lmc.py 14 28`, `python3 activities/qlearn.py`.
- **Check the content:** `python3 tools/check_content.py` (Python 3, no packages). It should print *All checks passed*.
- **Rebuild the PDF:** install pandoc (2.19+), Google Chrome or Chromium, and `pip install playwright`; then run `python3 tools/build_pdf.py`. The PDF is written to `Lab404_Final_Markdown_Content.pdf` (not committed).

## Version information

- **Version 3.0 — Stage 3 final (November 2026).** Learning design added to all 21 topics (story, prediction, checkpoint, answer key), beginner-safe network labs, local images in place of hot-linked ones, missing answers completed, consistency with the final Study Guide, slides and videos checked. The commit identifier of the submitted snapshot is recorded in our Final Submission Report.
- Version 2.0 — Stage 2 (7 November 2026): eight full modules, Topics 1–21.
- Version 1.0 — Stage 1 (October 2026): module outline and one developed topic.

Earlier drafts are not in the current folders but remain available in the Git history.

## Known limitations

- The 3D hardware images are realistic renders made with Blender, not photographs of specific products. Our network did not allow downloading photos from image libraries, and we chose not to hot-link external images.
- Network labs show example outputs from Windows, macOS and Linux; menu names and output layout can differ slightly between operating-system versions.
- A few references and the optional online LMC simulator are external websites. Every activity has an offline version, but following the reference links needs the Internet.
- The Study Guide's Casebook (D1) and AI Lab Day (C8) exist only in the Study Guide; this repository does not repeat them.
- The modules are long (the core route is about 28 hours of study). The *Start here* learning path and the ⭐ markers show what can be skipped.
