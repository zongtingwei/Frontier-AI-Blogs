# Improving Multimodal Interactive Agents with Reinforcement Learning from Human Feedback

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/285674cd43703a548d92ca607e45da7a362d5f5f2a9d1e3b7ae50dbf18076e12.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2022-11-21

DeepMind's technical report describes using RLHF to improve a multimodal interactive agent (MIA) trained via imitation learning in a 3D simulated Playhouse environment. Annotators gave binary labels on whether the agent progressed or regressed toward goals within episodes, yielding 364,690 episodes and about 5.104 million feedback signals; from these, an Inter-temporal Bradley-Terry (IBT) reward model learns rewards by comparing utility at different moments within a trajectory, combined with behavior cloning and contrastive self-supervised losses. A BC+RL agent (71M parameters) is trained with RL in a 'setter-replay' environment that replays human setter behavior; on scripted probe tasks its success rate is roughly double the BC baseline, and across a 162-scenario test suite and live interactive evaluations it significantly beats BC with an overall success rate of 89% (93% of humans under comparable conditions) while completing tasks faster. BC+RL also outperforms a doubled-size BC model (165M vs 71M), improves monotonically across scales (5M/18M/71M/165M), and after two improvement iterations surpasses humans on the 'Build a tower' task.

## Practical use

Provides a complete reference pipeline for applying RLHF to embodied multimodal agents, including inter-temporal preference labeling, IBT reward model design, the setter-replay training setup, hyperparameter tables, and evaluation methods (scripted tasks, STS, online interaction tests), useful for designing RL training where programmatic rewards cannot be written.

## Evidence and limitations

Results come from DeepMind's simulated Playhouse environment and 2022 experiments, and rely on setter replay, so no true bidirectional interaction is learned; RL gains are larger on instruction-following than question-answering tasks. The method assumes humans can correctly label intermediate progress/regressions and may favor local temporal judgments, producing myopic agents; the reward model is valid only near the current policy and requires continuous new annotations; and some success-rate figures (89% vs 92%/93%) differ slightly across sections of the report.

[Source](https://arxiv.org/pdf/2211.11602)
