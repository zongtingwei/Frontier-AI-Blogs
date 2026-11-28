# Inside Hy4: Tencent's AI Team Answers Reddit's Questions

[Tencent Hunyuan blogs](../../../../indexes/en/tencent/README.md) · [Browse by year](../../../../indexes/en/tencent/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-27

After open-sourcing the Hy4 and Hy4 flash weights, Tencent's Hy team held a two-hour AMA on Reddit's r/LocalLLaMA on November 21, receiving over 300 comments. The team described Hy4 as a general-purpose model with substantial room for improvement (especially in post-training and large-scale RL) and said it plans to train larger models; on architecture, it weighed GQA against MLA and chose MLA after using DSA to reduce MLA's decoding compute cost. Hy4 flash uses RL to shorten chains of thought, while Hy4's long CoT is used for distillation; the team cited overthinking as the hardest post-training problem, reward hacking driven by an environment-design gap as the biggest challenge, and noted that cybersecurity training covers only defensive tasks to avoid over-refusal.

## Practical use

Readers get first-hand official answers on Hy4's architecture decisions (MLA+DSA), RL training difficulties, model positioning and future plans, plus the team's views on open sourcing, safety tuning, and internal model use—useful for open-source users choosing and deploying these models.

## Evidence and limitations

The content consists of verbal AMA responses from team members—subjective statements and plans without benchmark data or technical reports to back them. RSI capability is described as early-stage, and future product plans do not represent shipped features.

[Source](https://www.tencent.com/inside-hy4-tencents-ai-team-answers-reddits-questions)
