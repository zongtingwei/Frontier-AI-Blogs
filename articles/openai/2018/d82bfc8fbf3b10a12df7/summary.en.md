---
article_id: d82bfc8fbf3b10a12df7
source_content_hash: f1f9dbe4162a99115e7e777723af02558bc1f9d12db7a417ccf89df523177004
source_summary_hash: fa80a433760a1d7f7277a2db7c6fae7ce17f2f45dd33d464a25b552f45868dbd
generated_at: '2026-12-18T01:59:27+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We’ve used these environments to train models which work on physical
  robots.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:44+00:00'
  input_hash: 9b5d8d5de336f90581a97602a8a0e1b606e88fc9085a6176af0db8f9fe2650f8
---

# Ingredients for robotics research

OpenAI released eight open-source robot simulation environments built on MuJoCo and Gym (four on the Fetch platform, four on ShadowHand), along with a Baselines implementation of Hindsight Experience Replay (HER), all drawn from its past year of research and used to train models that work on physical robots. The environments use sparse rewards by default (-1 for not achieving a goal, 0 for success), with a dense-reward version also available per environment. Experiments show DDPG + HER substantially outperforms other configurations under sparse rewards, successfully learning a policy, while plain DDPG largely fails to learn.

## Practical use

The environments can be used directly in Gym as goal-oriented manipulation tasks that are harder than older MuJoCo continuous-control environments. The post also lists nine research directions for improving HER (such as automatic hindsight goal selection, unbiased HER, and combining HER with HRL or on-policy algorithms) as research topic ideas, and documents goal-environment compatibility changes to the Gym API and code usage.

## Evidence and limitations

The reported results are evaluations in simulation; OpenAI states it has used these environments to train models that work on physical robots, but the post gives no specific real-robot data. The conclusions come from DDPG+HER comparison experiments on this release's task set and do not necessarily generalize to other RL settings.

[Source](https://openai.com/index/ingredients-for-robotics-research)
