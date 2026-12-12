# UI-TARS-2 Technical Report: Advancing GUI Agents with Multi-Turn Reinforcement Learning

[ByteDance Seed reports](../../../../indexes/en/bytedance/reports.md) · [Archived PDF](files/6a2df5206955e0eab044e1bc4e0ed9239439e0377f79d179044da41a0bd5c603.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-09-05

ByteDance Seed introduces UI-TARS-2, a GUI-centric native agent model with a 532M vision encoder plus a MoE LLM of 23B activated parameters (230B total), initialized from the Seed-thinking-1.6 pretraining checkpoint. Training rests on four pillars: a data flywheel iterating CT, SFT, RFT, and multi-turn RL with in-place thinking annotations and online interactive annotation; a stabilized multi-turn PPO framework (Decoupled GAE, Length-Adaptive GAE, value pretraining, asymmetric clipping); a hybrid GUI environment merging filesystem and terminal with GUI-SDK extensions; and a unified sandbox platform supporting large-scale rollouts, with vertical agents (GUI-Browsing, GUI-General, Game, GUI-SDK) merged via parameter interpolation. Reported scores include Online-Mind2Web 88.2, OSWorld 47.5, WindowsAgentArena 50.6, AndroidWorld 73.3, beating UI-TARS-1.5 and Claude/OpenAI baselines; with GUI-SDK, Terminal Bench 45.3, SWE-Bench Verified 68.7, BrowseComp-zh 50.5, BrowseComp-en 29.6; on games, an average normalized score of 59.8 (~60% of human level) on a 15-game internal collection and competitive LMGame-Bench results (e.g., Candy Crush 163.2 vs o3's 106.0). The report also analyzes rising training entropy, thinking-length changes, VLM-as-verifier feasibility (ORM F1 83.8), inference-time step scaling, and W4A8 quantization (generation speed 29.6→47 tokens/s, OSWorld 47.5→44.4).

## Practical use

Offers a reusable engineering and training blueprint for multi-turn RL agents: data flywheel cold-start and iterative data flow design, async stateful rollouts with streaming partially-filled training pools, PPO stabilization tricks (value pretraining, length-adaptive GAE), parameter-interpolation merging of vertical models, and hybrid-interface RL plus quantization deployment trade-offs. The training dynamics analyses (entropy, interaction turns, rewards) are directly useful for debugging large-scale agent RL.

## Evidence and limitations

All results are self-reported benchmark scores by the report authors, and comparisons depend on each baseline's evaluation settings (some results marked with † use an extended GUI-SDK action space). The 15 Games Collection is a self-built internal test set normalized against human references, while LMGame-Bench scores are means±std over three runs, so the two game evaluations use different protocols; the ORM has a relatively high false-positive rate, and while no obvious reward hacking was observed, this relied on manual inspection; long-horizon planning tasks like Tetris and Sokoban remain weak; quantization degrades OSWorld accuracy, showing an efficiency-precision trade-off; all results are as of report publication (September 2025 arXiv v2).

[Source](https://arxiv.org/pdf/2509.02544)
