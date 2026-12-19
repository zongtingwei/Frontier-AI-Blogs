---
article_id: 4e33c3e8216e3e5b8a48
source_content_hash: fc9a71d082a7fa0f17cd8b71cff708cd6cc0b79aa8dfc8f130cde7eb578e22fa
source_summary_hash: 739043134296c08d4eae80d987251f110e9a340ace017f96124365a378db90a5
generated_at: '2026-12-19T06:35:46+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Trained on 70,000 hours of IDM-labeled online video, our behavioral
  cloning model
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:00+00:00'
  input_hash: cfd4058db2a7837201c5f5b51ed84a9a85062940188f2346558fe2c3d3f6ffb7
---

# Learning to play Minecraft with Video PreTraining

OpenAI proposed Video PreTraining (VPT), a semi-supervised imitation learning method: an inverse dynamics model (IDM) is trained on a small set of contractor data labeled with keyboard and mouse actions, then used to label 70,000 hours of web video for behavioral cloning. The resulting VPT foundation model learned skills like chopping trees and crafting planks and a crafting table; after behavioral cloning fine-tuning it could craft wooden and stone tools, and after reinforcement learning fine-tuning it crafted a diamond pickaxe in 2.5% of 10-minute episodes—the first computer agent to craft diamond tools in Minecraft, a task skilled humans average over 20 minutes (24,000 actions) to complete.

## Practical use

Shows how to use an IDM to label unlabeled video for large-scale behavioral priors and the full pipeline combining behavioral cloning with RL fine-tuning; OpenAI also released the contractor data, Minecraft environment, model code, and weights for reproduction or the MineRL NeurIPS competition.

## Evidence and limitations

Results are validated only in Minecraft; applications to other domains (e.g., computer operation) are the authors' analogical speculation based on open-endedness and native human interfaces. The 2.5% diamond pickaxe success rate is far from reliable mastery, and the post reflects the models and open resources as of 2022.

[Source](https://openai.com/index/vpt)
