---
article_id: 94fb44406a26971b792e
source_content_hash: 5b66ae7b316226705fdcf2510c9b988a3161a7da7b3ec1f2415b9b46e32b18ad
source_summary_hash: e6746641d886fabe670cca927fb0097c068586c00a08452f22174eaf67bc0b2d
generated_at: '2026-11-16T15:50:21+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: produce α values between 0.5 and 0.9. Interestingly, we also
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:51+00:00'
  input_hash: 305bc317679dcd08eb96472a26124900a06a6a0786c3f94871dbbbd692e7b467
---

# Fast Inference from Transformers via Speculative Decoding

Speculative decoding uses a smaller approximate model Mq to autoregressively generate γ candidate tokens, which the target model Mp verifies in parallel; speculative sampling (accepting samples where q(x)≤p(x), otherwise resampling from norm(max(0, p−q))) guarantees the output distribution is mathematically identical to using the target model alone. The report derives the expected tokens per step (1−α^(γ+1))/(1−α), wall-clock speedup (1−α^(γ+1))/((1−α)(γc+1)), and optimal γ selection, where α is the acceptance rate and c the relative cost of the approximate model. Experiments on TPU-v4 with batch size 1 used T5-XXL (11B) as target with T5-small (77M), T5-base (250M), and T5-large (800M) as approximate models: measured speedups of 3.4X/2.6X (temp=0/1) for English-German translation and 3.1X/2.3X for CNN/DM summarization, with α around 0.5–0.9 and approximate models about two orders of magnitude smaller usually optimal. Additional tests covered LaMDA 137B with 100M/2B/8B approximators (α 0.57–0.75), a 97M GPT-like model, and even zero-cost bigram approximators (English-German α≈0.2, 1.25X at γ=3); appendices include correctness proofs, comparison with rejection sampling, beam search application, and a speedup upper bound for a loose parameter l (e.g., 5X at l=0.1).

## Practical use

Offers a Transformer autoregressive inference speedup that requires no architecture changes or retraining and strictly preserves the output distribution (including stochastic sampling); the formulas directly help choose approximate model size and γ given α and c, and the appendix proofs and engineering comparisons serve as implementation references.

## Evidence and limitations

The speedup trades increased arithmetic for memory-bandwidth-bound settings with spare compute; the wall-clock analysis assumes i.i.d. β and cost-free parallelization of γ+1 target model runs. Experiments cover only text tasks, batch size 1, single TPU-v4, T5/LaMDA/GPT-like models versus T5X baselines; beam search is only sketched without deep analysis, and speedups are measured values from the implementation at that time.

[Source](https://arxiv.org/pdf/2211.17192)
