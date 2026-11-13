---
article_id: f46017bf5f77e5177263
source_content_hash: ffc0743ea0c729f0542c7bd2f41bce764ad2fd2bb46e44fbdbc56fc45fb62ee6
source_summary_hash: 08a461c8b215c26a4284bb42a8fa840ab73e53602bf0a8fb72b6ba7a6ca463cb
generated_at: '2026-11-13T15:45:30+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: the EMA decay rate for the teacher network should always be zero for
  CT
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:12+00:00'
  input_hash: 966e24d73feae19eb860771064d32507fcab6d8e0d7e7236428a9638fe91470f
---

# Improved Direct Training of Consistency Models and Image Generation Evaluation

The report introduces improved consistency training (iCT), which learns one- or few-step generation directly from data without distilling a pretrained diffusion model; a theoretical counterexample shows that mismatched teacher and student parameters can remove the original asymptotic objective's signal for learning the data distribution, motivating removal of the teacher's exponential moving average from the training objective while retaining student parameter averaging for inference. The method replaces LPIPS, which relies on pretrained features, with Pseudo-Huber loss and combines inverse noise-interval weighting, less sensitive noise embeddings, dropout, a discretization curriculum that periodically doubles the number of steps, and log-normal noise sampling; ablations show improved sample quality and lower variance in parameter-update norms with Pseudo-Huber loss. The deeper iCT-deep achieves one-step FIDs of 2.51 and 3.25 on unconditional CIFAR-10 and class-conditional ImageNet 64×64, respectively, falling to 2.24 and 2.77 with two steps and outperforming the prior consistency-training and distillation results listed in the report, although its best results also use deeper networks and larger batches, and these two benchmarks do not establish comparable benefits for high-resolution tasks or total training cost.

## Practical use

The report provides individually testable training changes for reproducing few-step image generation, particularly the distinction between teacher updates and inference-time parameter averaging. It also supports investigation of losses without LPIPS and the effects of discretization granularity and noise sampling on generation quality.

## Evidence and limitations

Most ablations use CIFAR-10, most cross-method comparisons cite previously reported results, and some GANs using ImageNet-pretrained features are excluded. FID and related metrics measure benchmark sample distributions rather than application quality directly, and a single network evaluation does not establish end-to-end latency or training cost.

[Source](https://arxiv.org/pdf/2310.14189)
