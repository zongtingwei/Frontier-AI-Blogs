---
article_id: 9c17a43a4e75d5ec98c9
source_content_hash: 6334eb9babcdec9510ed9c5181142855ca784507f3f193e065e1fea6feaa3cd8
source_summary_hash: 3812015e4668e12b2efac7529d1e5fe671f8b378dfe22d8fb5bb6b79142ace29
generated_at: '2026-11-28T15:03:14+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: joined Reddit’s r/LocalLLaMA community for a two-hour
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-28T15:03:56+00:00'
  input_hash: 83810442c18933f3a233359f6b07dd4de90d92864a4aa8ddd3abceddcbac2a38
---

# Inside Hy4: Tencent's AI Team Answers Reddit's Questions

After open-sourcing the Hy4 and Hy4 flash weights, Tencent's Hy team held a two-hour AMA on Reddit's r/LocalLLaMA on November 21, receiving over 300 comments. The team described Hy4 as a general-purpose model with substantial room for improvement (especially in post-training and large-scale RL) and said it plans to train larger models; on architecture, it weighed GQA against MLA and chose MLA after using DSA to reduce MLA's decoding compute cost. Hy4 flash uses RL to shorten chains of thought, while Hy4's long CoT is used for distillation; the team cited overthinking as the hardest post-training problem, reward hacking driven by an environment-design gap as the biggest challenge, and noted that cybersecurity training covers only defensive tasks to avoid over-refusal.

## Practical use

Readers get first-hand official answers on Hy4's architecture decisions (MLA+DSA), RL training difficulties, model positioning and future plans, plus the team's views on open sourcing, safety tuning, and internal model use—useful for open-source users choosing and deploying these models.

## Evidence and limitations

The content consists of verbal AMA responses from team members—subjective statements and plans without benchmark data or technical reports to back them. RSI capability is described as early-stage, and future product plans do not represent shipped features.

[Source](https://www.tencent.com/inside-hy4-tencents-ai-team-answers-reddits-questions)
