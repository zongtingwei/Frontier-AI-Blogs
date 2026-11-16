---
article_id: 055c7b38867515f18bb2
source_content_hash: 1c005705d6fef04395ae856708c20e6e5110ae9f096435fffe1ca032a57dec01
source_summary_hash: 1c1b779e8ca92d7d7914eb0f16e990a248882532496281220161a24101309969
generated_at: '2026-11-16T15:50:23+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Agents trained to optimise rewards delivered from IBT reward models
  improved with respect to all of our metrics
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T16:00:42+00:00'
  input_hash: b4e8dc0fd1ee6e80066c83d5f1265936b1da39e31e62350835c4ee713f0d9ab8
---

# Improving Multimodal Interactive Agents with Reinforcement Learning from Human Feedback

DeepMind's technical report describes using RLHF to improve a multimodal interactive agent (MIA) trained via imitation learning in a 3D simulated Playhouse environment. Annotators gave binary labels on whether the agent progressed or regressed toward goals within episodes, yielding 364,690 episodes and about 5.104 million feedback signals; from these, an Inter-temporal Bradley-Terry (IBT) reward model learns rewards by comparing utility at different moments within a trajectory, combined with behavior cloning and contrastive self-supervised losses. A BC+RL agent (71M parameters) is trained with RL in a 'setter-replay' environment that replays human setter behavior; on scripted probe tasks its success rate is roughly double the BC baseline, and across a 162-scenario test suite and live interactive evaluations it significantly beats BC with an overall success rate of 89% (93% of humans under comparable conditions) while completing tasks faster. BC+RL also outperforms a doubled-size BC model (165M vs 71M), improves monotonically across scales (5M/18M/71M/165M), and after two improvement iterations surpasses humans on the 'Build a tower' task.

## Practical use

Provides a complete reference pipeline for applying RLHF to embodied multimodal agents, including inter-temporal preference labeling, IBT reward model design, the setter-replay training setup, hyperparameter tables, and evaluation methods (scripted tasks, STS, online interaction tests), useful for designing RL training where programmatic rewards cannot be written.

## Evidence and limitations

Results come from DeepMind's simulated Playhouse environment and 2022 experiments, and rely on setter replay, so no true bidirectional interaction is learned; RL gains are larger on instruction-following than question-answering tasks. The method assumes humans can correctly label intermediate progress/regressions and may favor local temporal judgments, producing myopic agents; the reward model is valid only near the current policy and requires continuous new annotations; and some success-rate figures (89% vs 92%/93%) differ slightly across sections of the report.

[Source](https://arxiv.org/pdf/2211.11602)
