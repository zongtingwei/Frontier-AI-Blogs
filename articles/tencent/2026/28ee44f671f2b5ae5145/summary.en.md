---
article_id: 28ee44f671f2b5ae5145
source_content_hash: dc3660b3ee21c757764dccb3a69a06d4ffc8f5aba2b83cbe1d5df4b7a4d9528c
source_summary_hash: 34570193592ca254ac5a8e60043319fd1baf8a8c544528d592acfee083ecb0b9
generated_at: '2026-11-16T07:19:16+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Hy4 substantially scales up both pre-training and post-training
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:20:26+00:00'
  input_hash: 3b5142d4d1e7fc8cddf6389d5cc074c7fb467228c7c0b75c2d781af45529cddf
---

# Introducing Hy4

Tencent released Hy4, which scales up both pre-training and post-training compared with Hy4 preview and adds vision capabilities and computer operation (CLI/GUI) support for the first time, alongside improvements in instruction following, long context, long-horizon tasks, and deep research. The company reports it ranks first among open-weight models on 579 real-world tasks in a finance benchmark, and that hallucination rate on internal evaluation dropped from 15.76% to 5.45%; HyCell, HyPDE, and Jev variants trained automatically in conjunction with Hyra 2.0 achieved gains on their respective benchmarks. The model is live on Tencent Cloud and OpenRouter, with plans to open-source the weights and release a system card.

## Practical use

The blog offers official benchmark data, example prompts, API pricing, and safety evaluation conclusions across vision, frontend and game development, finance office work, research, and AI R&D, useful for assessing Hy4's fit in real workflows.

## Evidence and limitations

Most data come from Tencent internal benchmarks, self-reported product evaluations, and partner feedback, with many evaluation sets not public. The blog concedes gaps with top closed-source models in research-level math and long-horizon coding, and the biosecurity score of 30.4/100 is an internal-threshold assessment rather than independent verification.

[Source](https://hunyuan.tencent.com/hy4)
