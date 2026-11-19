---
article_id: b2aefc7235edebc9491a
source_content_hash: 948499534adddcf196dd6c3bb35d16347e7411537cc6fd24be9489379843bd8f
source_summary_hash: 07af29f714544f7a93146f46ac4af6889c741e924bf31f32a1215da48e16a87e
generated_at: '2026-11-19T03:46:13+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: featuring 224B total parameters (including 64B Engram parameters) with
  just 12B active parameters per token
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T03:47:00+00:00'
  input_hash: 6f28793caff68358370a4126540fa305cb26a19b6130a4b815be7f0d7632961e
---

# Introducing Hy4 flash: Ultimate cost-efficiency for everyday productivity

Tencent released Hy4 flash, a cost-efficient model for everyday tasks with 224B total parameters (including 64B Engram parameters), 12B active parameters per token, native multimodality, and 1M token context, priced below Hy4. Cost reductions come from hybrid attention, LatentMoE, self-distillation, reinforcement learning, and 4-bit quantization; the company-built WorkIndex benchmark shows per-task cost at 1/13 of Hy4 preview with slightly higher performance. The model is available on Tencent Cloud TokenHub, WorkBuddy, Yuanbao and other platforms, with open weights on GitHub and Hugging Face.

## Practical use

Provides architecture specs, pricing, and Tencent's internal benchmark data (efficiency and quality comparisons across WorkBuddy, WeChat Pay, Enterprise WeChat, Honor of Kings, ima, QQ, Marvis), useful for model selection on everyday office tasks; open weights enable local deployment.

## Evidence and limitations

Performance and cost figures come mainly from Tencent's own WorkIndex benchmark and internal blind tests (85 internal users, 259 tasks); business-line gains are company-reported and not independently verified. For complex long-horizon coding tasks, Tencent still recommends Hy4.

[Source](https://hunyuan.tencent.com/hy4-flash)
