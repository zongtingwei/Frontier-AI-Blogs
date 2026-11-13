---
article_id: ebca96141967cf500818
source_content_hash: a51abb0768d0168a08d8ad9b0fbbcac292635cf073cb7bef61c691fe77aaedf6
source_summary_hash: aa72139b1f53a4c5f002e181adfb82347b3154c7d257dd572b2e16afecf3737c
generated_at: '2026-11-13T15:25:37+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: GPT-5 produced new, concrete steps in ongoing research across mathematics,
  physics, astronomy
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:35:34+00:00'
  input_hash: 1883b0eb8170e79deb286e6084443b4a28a99841a8014df8112c97ebc931ba96
---

# Technical Report on Early Science Acceleration Experiments with GPT-5

This November 20, 2025 report compiles case studies from researchers inside and outside OpenAI using GPT-5 and GPT-5 Pro in mathematics, physics, astronomy, computer science, biology, and materials science, organized into four chapters: independently rediscovering known frontier results, deep literature searches, human–AI collaboration, and obtaining new results. Examples include improving a convex-optimization step-size condition from 1/L to 1.5/L and rederiving SL(2,R) Lie symmetries of Kerr black-hole PDEs; locating existing solutions to 10 Erdős problems in older work by Szemerédi, Pommerenke, and others; analytically integrating cosmic-string gravitational-radiation power spectra and developing reduced-order models and numerical optimization for ICF thermonuclear burn propagation; and solving Erdős problem #848, raising an online-algorithm competitive-ratio lower bound to approximately 1.11√d, deriving tree-subgraph counting inequalities, and proving identifiability for a COLT open problem, with all new mathematical results carefully checked by human authors. Failures included an incorrect cold-start answer about black-hole symmetries, persistence with an invalid argument and hallucinated citations for clique-avoiding codes, and numerical-design errors requiring human correction.

## Practical use

The cases illustrate concrete research workflows for using warm-up prompts and scaffolding on difficult problems, conducting cross-disciplinary literature searches, and verifying AI-generated proofs and results, with linked conversations showing prompts and divisions of labor. A biology example demonstrates how to derive mechanistic hypotheses from flow-cytometry data and design follow-up wet-lab experiments.

## Evidence and limitations

These are selected, small-scale experiments dependent on expert prompting and human verification, with sensitivity to wording and limited reproducibility; the model can make confident errors and hallucinate sources, as in the clique-avoiding codes case, where failing to identify Alon's existing proof nearly led to a mistaken novelty claim. The biology findings are mechanistic interpretations and hypotheses from in vitro experiments, with immunological conclusions not validated through formal peer-reviewed publication; the ICF case uses a simplified static model rather than a real implosion simulation, reported efficiency gains such as approximately 1,000-fold compression are authors' personal estimates, and the Erdős solution builds on existing forum ideas from van Doorn, Cambie, and others, with AI contributing one key step.

[Source](https://cdn.openai.com/pdf/4a25f921-e4e0-479a-9b38-5367b47e8fd0/early-science-acceleration-experiments-with-gpt-5.pdf)
