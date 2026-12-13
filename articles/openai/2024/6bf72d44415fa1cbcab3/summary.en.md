---
article_id: 6bf72d44415fa1cbcab3
source_content_hash: b0381277c90023bbc8599630095c0c9932fc063574ff02f337004e25f8679d93
source_summary_hash: f98ace5f0dc86b254958654b0fe09ee2a7dc8b494b1126bf73dd0ac9ac7c94be
generated_at: '2026-12-13T13:06:09+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Harri Edwards†       Jan Leike†       Nat McAleese      Yuri Burda
  †
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T13:07:05+00:00'
  input_hash: 6ff9a701a6cc997298f081dfb32dc2325e82199f9e6631ec4ca0a0c82f845b68
---

# Prover-Verifier Games Improve Legibility of LLM Outputs

This technical report (arXiv:2407.13692) studies legibility on grade-school math (GSM) problems: chain-of-thought solutions optimized only with reinforcement learning on answer correctness are accurate but oddly styled, and time-limited human evaluators (45 seconds per problem) judge them with notably lower accuracy and speed. The report proposes checkability training inspired by Prover-Verifier Games: small verifiers are iteratively trained to predict whether solutions are correct, while a "helpful" prover produces correct solutions the verifier accepts and a "sneaky" prover produces incorrect solutions that fool the verifier, with provers trained via PPO mainly using a Signed Relative Convincingness (SRC) reward. Results show verifier robustness to various sneaky-only attacks improves over training rounds; sneaky provers produce subtler flaws (higher average GPT-4 segment validity scores, lower human judgment accuracy); and helpful provers improve pass rates while human evaluation accuracy and speed recover to near-initialization levels. The authors claim legibility to small LLM verifiers transfers to humans. Key boundaries: training dynamics are stable when verifier compute is roughly 10^-3 to 10^-1.8 times the prover's, but fail when the verifier is too small (10^-4) or comparable in size to the prover; the method carries a "legibility tax," underperforming the pure correctness-optimization baseline.

## Practical use

It shows how adversarial training with small verifiers keeps model chain-of-thought human-checkable while improving solution accuracy. The report provides complete reward designs (SRC/CGC/goodharting), verifier-scale sensitivity experiments, and a human evaluation pipeline (75 annotators, 45-second time limits, ~16,000 data points) reusable for verifiable tasks with ground-truth answers, and offers scalable oversight researchers empirical reference points plus a theoretical result equating Stackelberg equilibria with completeness/soundness.

## Evidence and limitations

Experiments were run only on GSM, one relatively simple dataset, augmented with ~100,000 ChatGPT-synthesized samples, with no cross-domain generalization studied; the method requires ground-truth answers at training time and does not apply where labels are hard to obtain. Verifier robustness was tested only against limited black-box attacks (no white-box or broader attacks), some human evaluations (Fig. 7b, S5c, S6) came from pilot experiments with design flaws, hyperparameters were not fully tuned for all schemes, and as a research report it does not guarantee production-system performance.

[Source](https://arxiv.org/pdf/2407.13692)
