---
article_id: ea319faa4f00db0e5037
source_content_hash: cc10d5edf24c9264c5de9e1338cf64e5d7dfda69e0cfb1ab6e74d547ad3a4e8f
source_summary_hash: 16161a5c5a33dde5c41dff449f3e582915f85903b17242c9d0faa08a80e31b37
generated_at: '2026-11-13T15:29:39+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: reaching 1.5B parameters on ImageNet 512×512
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:38:21+00:00'
  input_hash: 9ca531c175449e7eab6df5be2b8d8b4b00125830292de1cf07a9701ef13db158
---

# sCM: Simplifying, Stabilizing, and Scaling Continuous-Time Consistency Models—ICLR 2025 Technical Report

This ICLR 2025 technical report by OpenAI researchers Cheng Lu and Yang Song introduces sCM to address unstable continuous-time consistency model (CM) training, using TrigFlow to unify EDM and Flow Matching parameterizations alongside identity time transformation cnoise(t)=t, positional time embeddings, adaptive double normalization, tangent normalization with c=0.1, adaptive weighting, tangent warmup, JVP rearrangement, and a Flash Attention JVP implementation. Using EDM2 architectures from S to XXL, the report trains sCT and sCD on CIFAR-10 and ImageNet at 64×64 and 512×512, scaling continuous-time CMs to 1.5B parameters; two-step FID scores are 2.06 on CIFAR-10 versus the teacher's 2.01, 1.48 on ImageNet 64×64 versus 1.33, and 1.88 on ImageNet 512×512 versus 1.73, with the report describing the two-step generation gap to the best diffusion models as under 10%. Scaling experiments show sCD's relative FID gap remaining constant with model size, matching its diffusion teacher's scaling behavior, while offering greater sample diversity and better guidance compatibility than VSD; appendices provide discrete-time sCM, an adaptive VSD (aVSD) objective, and detailed experimental settings.

## Practical use

Provides a complete training recipe for reproducing and improving few-step diffusion generation and distillation: TrigFlow simplifies the shared formulation, Appendices A/E give continuous- and discrete-time sCM pseudocode, Appendix F supplies the Flash Attention JVP algorithm, and Appendix G lists full hyperparameters across CIFAR-10 and ImageNet model sizes. Scaling curves and comparisons of sCT with sCD can also inform method selection.

## Evidence and limitations

Evidence is limited to CIFAR-10 and ImageNet generation, and the report acknowledges visible artifacts in two-step sCM and a small remaining gap to the best diffusion models; sCT has higher variance and performs worse than sCD at large scale in the ImageNet 512×512 latent space, while sCD depends on the pretrained diffusion model's quality and architecture. The stability improvements require substantial architectural changes that may not suit some diffusion architectures, FID does not capture all semantic detail, and higher-resolution image and video generation remain to be validated.

[Source](https://arxiv.org/pdf/2410.11081)
