---
article_id: 4e33c3e8216e3e5b8a48
source_content_hash: 78c5c6d6b01ef7aaec6642c4f069bcedd6812bf4d5403b1d99c465812e0d8426
source_summary_hash: 15575a38f913430809a26f56a07aba4c9a0fe3520d32c076c48f27b027aef3ef
generated_at: '2026-11-13T10:50:32+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We can then use the trained IDM to label a much larger dataset of online
  videos
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:53+00:00'
  input_hash: 78159669c8983b00ed2cdd3b040befba06bef4bdcde34f7e4952a74307fca787
---

# Learning to play Minecraft with Video PreTraining

The study proposes Video PreTraining: an inverse dynamics model is trained on a small set of videos with synchronized actions, then used to label a large set of web videos with actions for behavioral cloning of keyboard and mouse control. A Minecraft model trained on 70,000 hours of labeled video learned behaviors like chopping wood and crafting tables; after RL fine-tuning with staged item rewards, it successfully crafted a diamond pickaxe in 2.5% of 10-minute episodes, showing video behavioral priors help on long-horizon tasks.

## Practical use

Offers a reusable approach for training agents from videos without action labels and supports comparing behavioral pretraining against RL from random initialization.

## Evidence and limitations

Experiments were only in Minecraft, with general computer operation left as future work; the diamond pickaxe result depends on fine-tuning and staged rewards, and the success rate does not indicate reliable mastery of the task.

[Source](https://openai.com/index/vpt)
