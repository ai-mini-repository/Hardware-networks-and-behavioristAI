# Activity files

Files used by the learning activities in `content/modules/`. They work **offline**: no installation, account or Internet connection is needed.

| File | Used in | How to open |
|---|---|---|
| `lmc.html` | Module 04, Lab 8.1 and Activity D | Double-click it, or drag it into any web browser. Type or load a program, enter inputs and press **Step**. |
| `lmc.py` | Module 04, Activity D (no-browser version) | In a terminal: `python3 lmc.py 14 28`. Prints a trace with and without `STA 99`. Needs Python 3, no extra packages. |
| `qlearn.html` | Module 07, Topic 18 and Lab 18.3 | Open in a web browser. Press **Play 1 episode**, **+10** or **+100** to train Byte in the 5 × 5 Lab 404 maze (α = 0.5, γ = 0.9, ε = 0.1 by default; you can change them) and watch the Q-values and arrows change. |
| `qlearn.py` | Module 07, Lab 18.3 (no-browser version) | `python3 qlearn.py`. Trains for 300 episodes (α = 0.5, γ = 0.9, ε = 0.1, fixed random seed 404) and prints the best Q-value per square after episodes 1 and 300. |

All four files were written by Team Whoisosy for this project.
