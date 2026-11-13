---
article_id: 3f1dba1af6d2533548b5
source_content_hash: 86a34a0fe61b60129e73fc0f8488a8364fd44a3e5fe6d7155aab61be16a51790
source_summary_hash: 42d92815ff343379f9f5b5007695b68a700df14a1ee4d853fd422d1479a8fa03
generated_at: '2026-11-13T10:50:34+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Participants will attempt to maximize agents’ performance using a fixed
  number of environment interactions.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:53+00:00'
  input_hash: 70196571829c61485541d4bc6a60d5ba5922525ce9900a2d3b275626a5a90fa8
---

# Procgen and MineRL Competitions

The article introduces two NeurIPS 2020 competitions OpenAI co-organized: Procgen evaluates sample efficiency and generalization under a fixed environment-interaction budget across 16 public environments and 4 secret test environments. MineRL requires agents to obtain a diamond in Minecraft from pixel inputs, limited to 8 million simulator samples and four days of single-GPU training, with over 60 million frames of human demonstrations provided. Organizers planned to retrain finalists' leading models from scratch to verify resource constraints.

## Practical use

Serves as a reference for designing RL evaluations: combining unseen environments, fixed resource budgets, human demonstrations, and organizer retraining to test algorithmic efficiency and generalization.

## Evidence and limitations

The article is a competition announcement with no 2020 final results reported; performance in game environments does not directly demonstrate real-world task performance, and the pickaxe result cited comes from the 2019 competition.

[Source](https://openai.com/index/procgen-minerl-competitions)
