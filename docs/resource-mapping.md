# Resource Mapping — Final (Stage 3)

This table shows where each Markdown topic is used in our three main learning resources. It updates the Stage 2 mapping to the final versions of all resources.

**Final resources and where they were submitted**

| Resource | Final version | Submitted under |
|---|---|---|
| Markdown content (this repository) | Version 3.0, `content/` | *Final Markdown Content and GitHub Repository* — `Whoisosy_Stage3_FinalMarkdown_Repository.zip` |
| Study Guide (*Lab 404 Field Book*, 23 Case Files + Casebook D1) and Test Bank (30 TF, 30 MC, 12 OE) | Final Study Guide and Test Bank V3.0 | *Final Study Guide and Test Bank* — `Whoisosy_Stage3_FinalStudyGuide_TestBank.zip` |
| PPT slides (81 slides) | Final PPT, Stage 3 | *Final PPT* — `Whoisosy_Stage3_FinalPPT.zip` |
| Video tutorials (4 cartoon episodes) | V01 *Byte's First Word* (5:34), V02 *The Stutter* (6:28), V03 *The Great Packet Race* (7:20), V04 *Maze Day* (7:10) | *Final Video Tutorials* assignment (the video files are not stored on GitHub because of their size) |

**How to read the table.** *Guide* gives the Case File and its first page in the final Study Guide PDF. *Test Bank* counts the questions tagged with that Case File (TF = true/false, MC = multiple choice, OE = open-ended). *Slides* are slide numbers in the final deck. *Video* gives the episode and time range. "— not selected" means the topic was deliberately left out of that medium; the reason is given below the table.

| Topic | Title | Module | Guide (Case File, page) | Test Bank | Slides | Video |
|---|---|---|---|---|---|---|
| 1 | Number systems | 01 | A1 (p. 9) | 2 TF · 1 MC | 6–10 | V01 0:56–3:42 (Why only two? · Reading a byte · Hex) |
| 2 | Digital data representation | 01 | A2 (p. 13) | 2 TF · 2 MC | 11–13 | V01 3:42–5:34 (One byte, three meanings) |
| 3 | Core components & Von Neumann model | 02 | A3 (p. 17) | 1 TF · 2 MC | 14–18 | V02 0:38–2:36 (Meet the team · The CPU loop) |
| 4 | RAM vs. storage & memory hierarchy | 02 | A4 (p. 22) | 2 TF · 1 MC | 19–24 | V02 2:36–4:02 (Why memory comes in layers) |
| 5 | Power-on to sign-in | 03 | A5 (p. 27) | 2 TF · 1 MC · 1 OE | 25–28 | V02 4:02–6:28 (The startup relay) |
| 6 | Program file to running process | 03 | A6 (p. 31) | 1 TF · 1 MC | 29 | — not selected for video |
| 7 | Buses, interrupts & DMA | 04 | A7 (p. 35) | 1 TF · 2 MC | 30 | — not selected for video |
| 8 | Hardware labs (LMC, Human Motherboard) | 04 | A8 (p. 39) | 1 TF · 1 MC | 31–34 | V02 1:24 (LMC demo inside "The CPU loop") |
| 9 | Network fundamentals & types | 05 | B1 (p. 44) | 2 TF · 1 MC | 38–42 | V03 0:35–2:05 (Packets) |
| 10 | Devices & transmission media | 05 | B2 (p. 49) | 1 TF · 1 MC | 43–44 | V03 2:05–3:14 (The box on the wall) |
| 11 | Addresses & protocols | 05 | B3 (p. 54) | 2 TF · 2 MC | 45–50 | V03 3:14–4:31 (Layers inside layers) |
| 12 | Web journey (eight stages) | 06 | B4 (p. 59) | 1 TF · 2 MC | 51–53 | V03 4:31–5:16 (One click, eight stages) |
| 13 | Firewalls | 06 | B5 (p. 63) | 2 TF · 1 MC · 1 OE | 54–57 | V03 5:16–5:58 (The gatekeeper) |
| 14 | Safe, evidence-based troubleshooting | 06 | B6 (p. 68) | 1 TF · 1 MC · 1 OE | 58–59 | V03 5:58–6:35 (evidence ladder) |
| 15 | Network labs (see your own network) | 06 | B7 (p. 72) | 0 TF · 1 MC | — not selected for slides | — not selected for video |
| 16 | What is behaviorist AI? | 07 | C1 (p. 77) | 1 TF · 1 MC | 63–64 | V04 0:41–1:45 (Learning from consequences) |
| 17 | Agent–environment loop & MDPs | 07 | C2 (p. 81) | 1 TF · 1 MC · 1 OE | 65 | V04 0:41–1:45 (the loop) |
| 18 | Rewards, Q-values & Q-learning | 07 | C3 (p. 85) | 2 TF · 2 MC · 1 OE | 66–69 | V04 1:45–3:37 (Q-learning) |
| 19 | Reward design & reward hacking | 08 | C4 (p. 89) | 1 TF · 1 MC · 1 OE | 70–72 | V04 3:37–4:54 (You get what you reward) |
| 20 | Rule-based vs. learning agents | 08 | C5 (p. 93) | 1 TF · 1 MC | 73–74 | V04 4:54–5:27 (Rules vs learning) |
| 21 | Applications, limitations & myths | 08 | C6 · C7 (p. 97, p. 101) | 3 TF · 2 MC | 75–76 (myths only) | V04 5:27–6:21 (myths) |

**Questions that combine topics.** Six open-ended Test Bank questions combine several Case Files: `[A1 · A2]` (Topics 1–2), `[A4 · A6]` (4 and 6), `[A3 · A8]` (3 and 8), `[B2 · B3 · B4]` (10–12), `[C5 · C8]` (20 and the Study Guide's AI Lab Day), and one `[D1 synthesis]` question that uses the whole module. The remaining Test Bank items (1 MC each for B7 and two for C8) test the Study Guide's lab days.

## Topics not selected for a medium, and why

| Topic | Not in | Reason |
|---|---|---|
| 6 · Program file to running process | Video | The 6-minute Part A episodes focus on the CPU loop, memory layers and startup; process creation and saving are taught in the guide (A6) and on slide 29 and checked by the Test Bank. |
| 7 · Buses, interrupts and DMA | Video | Abstract timing ideas are better learned on paper (polling calculations, DMA estimates); the doorbell analogy is on slide 30 and in the guide (A7). |
| 15 · Network labs | Slides, video | The labs are hands-on work on the learner's own laptop, which suits independent study (guide B7 and Module 06), not classroom slides or a video. |
| Optional ⭐ *Going further* sections (all modules) | Guide, Test Bank, slides, video | They go beyond the beginner level and are kept only in the Markdown for curious learners. |
| Study Guide Case Files C8 (AI Lab Day) and D1 (Casebook) | Markdown, slides, video | They are cross-topic practice that only makes sense in the independent-study guide. |

## Shared examples checked across resources

These examples appear in more than one resource; they were checked to give the same numbers and answers everywhere.

| Example | Value | Markdown | Guide | Slides | Video |
|---|---|---|---|---|---|
| Binary/hex conversion | 11001010₂ = 0xCA = 202 (the video uses 10101101₂ = 0xAD = 173 and 01000001₂ = 0x41 = 65, same method) | Module 01 §13 and Figure 1.3 | A1 lab | 9–10 | V01 |
| Uncompressed Full HD image | 1920 × 1080 × 3 bytes = 6,220,800 bytes (≈ 6 MB) | Module 01 §10.3 | A2 prediction (its lab, like the slides, uses 1280 × 720 × 3 = 2,764,800 bytes) | 12–13 (1280 × 720) | V01 (≈ 6.2 million bytes) |
| CPU comparison | 3.2 GHz × IPC 2.0 = 6.4 billion/s beats 4.0 GHz × 1.2 = 4.8 billion/s | Module 02 §4.2 | A3 | 17–18 | — |
| LMC addition | inputs 14 and 28 → 42; without `STA 99` → 28 | Module 04 Lab 8.1, Activity D | A8 | 31–34 | V02 |
| Download time | 100 MB at 100 Mbps = 8 s; 200 MB at 50 Mbps = 32 s | Module 05 §3.6, Activity B | B1 | 41–42 | — |
| Local or remote | 192.168.1.10/24 → 192.168.1.20 local, 192.168.2.20 remote | Module 05 §10.5, Activity C | B3 | 46–48 | V03 |
| Firewall first match | first matching rule decides; default BLOCK; broad rule shadows SSH block | Module 06 §14, Lab 15.3 | B5 | 54–57 | V03 |
| Q-learning worked example | α 0.5, γ 0.9: Q 2.0 → 3.65 | Module 07 §20 | C3 | 66 | V04 |
| Q-learning checkpoint | α 0.2, γ 0.9: Q 4.0 → 4.5 | Module 07 Lab 18.2 | C3 checkpoint | 67–68 | V04 |
| Reward hacking | robot vacuum hides dust; CoastRunners loops for points; Byte rewarded for wheel speed spins in circles | Module 08 §1, §6 | C4 | 70–72 | V04 (wheel speed, lagoon) |
