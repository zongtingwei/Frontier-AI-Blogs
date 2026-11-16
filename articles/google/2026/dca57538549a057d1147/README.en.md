# Accelerating Scientific Research with Gemini: Case Studies and Common Techniques

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/efa04214e1cae7315caa7dc44062c0a8a15e455c165f9181c3cd48e10755a742.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-03-06

This report collects human-AI collaboration case studies where researchers used Google's internal Gemini Deep Think, an enhanced reasoning model with parallel thinking, to solve open problems in theoretical computer science, information theory, cryptography, physics, and economics. Key results include the model autonomously constructing a counterexample overturning Korula et al.'s 2015 conjecture on online submodular welfare maximization; discovering via iterative self-correcting prompting a fatal flaw between the 'perfect consistency' definition and 'statistical consistency' construction in a preprint on SNARGs (LWE-based), independently confirmed by cryptographers Aayush Jain and Zhengzhong Jin; solving the 'simplex optimal' Steiner tree conjecture via the Kirszbraun extension theorem; improving the approximation ratio of tree algorithms in adversarial injection streaming from ~0.55067 to √2−2≈0.58579 using state-dependent thresholds; generalizing a theorem on the Courtade-Kumar conjecture and improving the high-noise threshold; and tightening a robust coreset size bound from O(Tm/ε·log(Tm/ε)) to O(Tm/ε)+Q. The report also summarizes common collaboration techniques—iterative prompting, cross-domain knowledge transfer, counterexample search, adversarial review, and neurosymbolic code verification loops (e.g., automatically pruning over 80% of ~600 candidate branches in solving cosmic string spectral integrals)—and notes failure modes such as confirmation bias and confidently stated technical hallucinations.

## Practical use

It is useful for understanding the practical capability boundaries of frontier reasoning models in mathematical proofs, algorithm improvement, and paper review. The 'AI-assisted research handbook' distilled in Section 2 (iterative refinement, problem decomposition, external theorem verification, context de-identification) can serve as a reference for designing human-AI collaboration workflows; the cryptography flaw discovery and neurosymbolic verification loop cases are directly applicable to building AI-assisted peer review.

## Evidence and limitations

All results come from the report's own self-described collaboration cases, most relying on human guidance and post-hoc verification (e.g., a circular argument once appeared in a local-search lower bound proof), so the model cannot be considered to have fully autonomously completed this work; some improvements are marginal (e.g., the perfect matching lower bound for regular bipartite graphs). The report acknowledges failure modes including confirmation bias, confident errors, and refusal to answer 'open problems,' and case results only stand after expert verification.

[Source](https://arxiv.org/pdf/2602.03837)
