# aisr-lab-500124263

**CSAI4014: Algorithms for Intelligent Systems and Robotics** (Autumn Semester 2026-27)
Laboratory Experiments 1-6, UPES Dehradun, School of Computer Science.

| | |
|---|---|
| Name | Krishna Mittal |
| SAP ID / Roll No. | 500124263 |
| Batch | D (B.Tech CSE AI & ML, B4) |
| Course teacher | Dr. Resham Raj Shivwanshi |
| Partner | _add your partner's name here if you worked in a pair_ |

## Contents
`aisr_common.py` holds the one shared helper (`conflicts()`, the eight-queens conflict counter used by Experiments 2 and 4).

| Folder | Experiment |
|---|---|
| `exp01-signals/` | Time and frequency domain, aliasing, pendulum |
| `exp02-queens/` | Eight queens: generate-and-test vs backtracking |
| `exp03-search/` | Breadth-first and depth-first search on a maze |
| `exp04-hillclimb/` | Hill climbing and random restarts |
| `exp05-rl/` | Q-learning on a grid world |
| `exp06-neural/` | Two-layer neural network on XOR |

## Sources and tools used
- CSAI4014 Laboratory Manual, Experiments 1-6 (code skeletons, theory and viva bank).
- NumPy, SciPy and Matplotlib documentation.
- An AI assistant (Claude, Anthropic) was used to scaffold the notebooks, write the missing helper code (maze carver, policy plot, zero-crossing period) and draft the discussions. All code was run end to end and the numbers in each discussion come from that run.

## How to run
```
python3 -m venv ~/aisr-venv
source ~/aisr-venv/bin/activate
pip install numpy scipy matplotlib jupyterlab
jupyter lab        # open each notebook and use Kernel > Restart & Run All
```
All seeds are fixed, so counts, success rates and losses reproduce exactly. Run times depend on the machine.
"# AISR-LAB-EXPERIMENTS500124263" 
