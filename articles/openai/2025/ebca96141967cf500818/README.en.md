# Technical Report on Early Science Acceleration Experiments with GPT-5

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/5295c9c3584250c6bbea5845309c0659183362ba1eccc351a665f6f2f3675ab7.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-11-20

This November 20, 2025 report compiles case studies from researchers inside and outside OpenAI using GPT-5 and GPT-5 Pro in mathematics, physics, astronomy, computer science, biology, and materials science, organized into four chapters: independently rediscovering known frontier results, deep literature searches, human–AI collaboration, and obtaining new results. Examples include improving a convex-optimization step-size condition from 1/L to 1.5/L and rederiving SL(2,R) Lie symmetries of Kerr black-hole PDEs; locating existing solutions to 10 Erdős problems in older work by Szemerédi, Pommerenke, and others; analytically integrating cosmic-string gravitational-radiation power spectra and developing reduced-order models and numerical optimization for ICF thermonuclear burn propagation; and solving Erdős problem #848, raising an online-algorithm competitive-ratio lower bound to approximately 1.11√d, deriving tree-subgraph counting inequalities, and proving identifiability for a COLT open problem, with all new mathematical results carefully checked by human authors. Failures included an incorrect cold-start answer about black-hole symmetries, persistence with an invalid argument and hallucinated citations for clique-avoiding codes, and numerical-design errors requiring human correction.

## Practical use

The cases illustrate concrete research workflows for using warm-up prompts and scaffolding on difficult problems, conducting cross-disciplinary literature searches, and verifying AI-generated proofs and results, with linked conversations showing prompts and divisions of labor. A biology example demonstrates how to derive mechanistic hypotheses from flow-cytometry data and design follow-up wet-lab experiments.

## Evidence and limitations

These are selected, small-scale experiments dependent on expert prompting and human verification, with sensitivity to wording and limited reproducibility; the model can make confident errors and hallucinate sources, as in the clique-avoiding codes case, where failing to identify Alon's existing proof nearly led to a mistaken novelty claim. The biology findings are mechanistic interpretations and hypotheses from in vitro experiments, with immunological conclusions not validated through formal peer-reviewed publication; the ICF case uses a simplified static model rather than a real implosion simulation, reported efficiency gains such as approximately 1,000-fold compression are authors' personal estimates, and the Erdős solution builds on existing forum ideas from van Doorn, Cambie, and others, with AI contributing one key step.

[Source](https://cdn.openai.com/pdf/4a25f921-e4e0-479a-9b38-5367b47e8fd0/early-science-acceleration-experiments-with-gpt-5.pdf)
