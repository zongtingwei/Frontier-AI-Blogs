---
article_id: ef204f120a474233f3b1
source_content_hash: 453706ecd5dd9b244206fcc3d28c810b71f54488bef34bc74d3c7bf2366f411d
source_summary_hash: 37aa5629a4b0e695819cef145250f5777f5957da913928bef2d2e8533a91171e
generated_at: '2026-11-16T15:51:18+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: "We cannot rule out that Gemini 4 Argon has reached this CCL for biological\n\
  \      information risk"
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:45+00:00'
  input_hash: 43e4be8d826d0564745ca8578eae0b9922db36a64f65d980af2e7e71f0e0f5e5
---

# Gemini 4 Argon Model Card

The report describes Gemini 4 Argon, a natively multimodal reasoning model built on a sparse mixture-of-experts (MoE) Transformer, supporting text, image, audio, and video inputs with up to 1M total input/output context tokens. It was trained on Google TPUs with JAX and ML Pathways on public web, code, licensed, user, and synthetic data with deduplication and safety/quality filtering, and is positioned for enterprise knowledge tasks (software engineering, legal, finance) and cyber defense, with a knowledge cutoff of March 2026. Evaluations cover agentic coding, ML engineering, computer use, multimodal, long-context, and cybersecurity; internal automated evaluations show multimodal content safety improvements over Gemini 3.1 Pro (Image-to-Text -9.29pp, lower is better), unjustified refusals reduced by 9.60pp, and refusal tone improved by 5.50pp, with expert red-teaming and child safety meeting release gates. Under the April 2026 Frontier Safety Framework, all three thresholds (CBRN biological, cybersecurity, and deception/situational awareness) were assessed as "cannot rule out" the CCL being reached, with residual risk judged below threshold via official safety cases and mitigations; harmful manipulation and ML R&D CCLs were not reached.

## Practical use

Documents the model's architecture, training data and processing, release channels, known limitations (hallucination, occasional timeouts, knowledge cutoff), automated safety evaluation figures, and official FSF capability threshold determinations, useful for model selection and risk assessment.

## Evidence and limitations

Evaluation results are Google self-reported, primarily from automated rather than human or red-team evaluations, and are not directly comparable to earlier model cards due to methodology changes; specific benchmark scores appear as charts without numerical values on this page. The "cannot rule out CCL" conclusions rely on official safety cases and mitigations, and product and policy statements reflect the October 2026 report date.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Argon-Model-Card.pdf)
