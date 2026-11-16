---
article_id: 93b3fe83f9f9971e524e
source_content_hash: 09f050b0922de973a12b4c005013317e6d93601d6af773adfbeea9a6fec7df39
source_summary_hash: 9d39dd6449ea20d5f701ace635df1124317fb97525eab116dbb87b18541ed589
generated_at: '2026-11-16T15:50:09+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we attribute this limitation to the left-skewed frequency distribution
  of rela- tive positions formed in LLMs pretraining
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:48+00:00'
  input_hash: df79d88b227532d7f84f3e1c2170af5ad3780fc4672c854b139c46ec29f44361
---

# STRING: Left-Skewed Relative Position Frequency Explains Short Effective Context Length, with a Training-Free Fix

This technical report explains why open-source LLMs' effective context length is often less than half their training length, attributing it to a left-skewed relative position frequency distribution from pretraining and post-training: distant position indices are rarely seen (e.g., with SlimPajama-627B at 2048 training length, positions at distance ≥1024 occur less than 20% of the time, and ≥1536 under 5%). Pretraining two 1.3B models from scratch on SlimPajama (2K and 4K windows, 1T tokens each), probe experiments show effective context length tracks position frequency growth more than maximum training length. The proposed training-free method STRING drops the low-frequency tail (~1/3 to 1/2 of training length), left-shifts high-frequency positions to cover it, and restores local adjacency via a local window W (default 128, W≥32), implemented with FlashAttention using diagonal sliding-window and left-shifted lower-triangular attention with near-zero overhead. On 4-needle NIAH, STRING averages 85.7% across seven open-source models trained at 2K–128K, beating DCA's 73.1% and vanilla RoPE's 67.8%; on RULER it adds 15 points for Llama3.1 70B and over 30 for Qwen2 72B (both reaching 100K effective length and surpassing GPT-4-128K's average), and on InfiniteBench it adds over 10 points for Llama3.1 70B, outperforming GPT-4-128K, Claude-2, and Kimi-chat.

## Practical use

Useful for understanding the position-frequency causes of long-context bottlenecks and improving RoPE-based open models' long-context performance without training; the report provides hyperparameter guidance (W≥32, S of L/3 to L/2), FlashAttention pseudocode, and efficiency tests (on an 80G A100, per-token time differs from standard Flash Attention by under 0.3 seconds and memory by under 5GB), enabling reproduction and evaluation.

## Evidence and limitations

Pretraining probes only covered training lengths up to 4K; position frequencies during long-context training stages (e.g., Llama3.1's multi-stage data) are unstudied. STRING improves in-training-length performance, not extrapolation; evaluation is confined to synthetic/retrieval benchmarks (RULER, InfiniteBench, NIAH) without systematic assessment of reasoning effects, and training-side distribution fixes are left to future work.

[Source](https://arxiv.org/pdf/2410.18745)
