---
article_id: 1ab20c13e7362050f5c1
source_content_hash: 624e7edb49c13a5c701b781cd64ea0208d8d2582aa7a12473e2d480e7b386f48
source_summary_hash: a459d3a7408a02d8671d8153b2f3e16e820b968dce744ec27db9178de9f88caa
generated_at: '2026-11-16T11:06:23+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: reduced the number of false positives by 25% for a large, de-identified
  UK mammography dataset
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:06:23+00:00'
  input_hash: f8f387f00bb67b3c05743d497b12dddf795085f9b0220c8e6cdbf756cb282556
---

# CoDoC: Learning when to rely on predictive AI and when to defer to clinicians

The blog introduces CoDoC (Complementarity-driven Deferral-to-Clinical Workflow), published in Nature Medicine by DeepMind and Google Research, an add-on system that requires no modification of the underlying predictive AI model. It trains on only three inputs per case — AI confidence score, clinician interpretation, and ground truth (typically a few hundred examples, with no access to medical images) — learning to accept AI decisions when the AI is more accurate and defer to clinicians otherwise. In theoretical evaluations on historical de-identified data, CoDoC reduced false positives by 25% on a UK mammography dataset without missing any true positives, cut cases needing clinician reads by two-thirds in simulations where AI could act autonomously, and showed hypothetical improvements in TB chest X-ray triage.

## Practical use

Offers healthcare AI developers a lightweight human-AI collaboration approach: compatible with proprietary models and requiring no model redesign, with code open-sourced for studying workflows that decide when to trust AI versus defer to clinicians.

## Evidence and limitations

The research is purely theoretical, based on historical de-identified data, and was not conducted in real-world clinical settings; the blog states that real deployment requires understanding clinician-AI interaction and validation with specific medical AI tools and settings; the read-reduction figure comes from simulations allowing autonomous AI action.

[Source](https://deepmind.google/blog/codoc-developing-reliable-ai-tools-for-healthcare)
