# CoDoC: Learning when to rely on predictive AI and when to defer to clinicians

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-07-17

The blog introduces CoDoC (Complementarity-driven Deferral-to-Clinical Workflow), published in Nature Medicine by DeepMind and Google Research, an add-on system that requires no modification of the underlying predictive AI model. It trains on only three inputs per case — AI confidence score, clinician interpretation, and ground truth (typically a few hundred examples, with no access to medical images) — learning to accept AI decisions when the AI is more accurate and defer to clinicians otherwise. In theoretical evaluations on historical de-identified data, CoDoC reduced false positives by 25% on a UK mammography dataset without missing any true positives, cut cases needing clinician reads by two-thirds in simulations where AI could act autonomously, and showed hypothetical improvements in TB chest X-ray triage.

## Practical use

Offers healthcare AI developers a lightweight human-AI collaboration approach: compatible with proprietary models and requiring no model redesign, with code open-sourced for studying workflows that decide when to trust AI versus defer to clinicians.

## Evidence and limitations

The research is purely theoretical, based on historical de-identified data, and was not conducted in real-world clinical settings; the blog states that real deployment requires understanding clinician-AI interaction and validation with specific medical AI tools and settings; the read-reduction figure comes from simulations allowing autonomous AI action.

[Source](https://deepmind.google/blog/codoc-developing-reliable-ai-tools-for-healthcare)
