---
article_id: 573bb749aa5bbf551798
source_content_hash: 3c06cb6f46b8cf5955998338f637615efd43e77449ed6453dfd953626ae8b564
source_summary_hash: 540a913f48cc9569b63e951c69f12ea3ed9953aa76943229369f1692b502d066
generated_at: '2026-11-16T15:51:57+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'delivers better coding,

  knowledge work, and multimodal performance, while providing better token-efficiency
  than'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:37+00:00'
  input_hash: abf2b21aafdca17cb97596e1fd7451a048a14c4d0c153ad15e75c09666298c8d
---

# Gemini 3.6 Flash Model Card

The Gemini 3.6 Flash model card introduces a natively multimodal reasoning model in the Gemini 3 series, built on Gemini 3.5 Flash and positioned as a workhorse balancing coding, knowledge work, and multimodal performance with better token efficiency than 3.5 Flash. It accepts text, image, audio, and video input with up to a 1M token context window and 64K token text output, was released in July 2026, and is distributed via the Gemini App, Google AI Studio, and the Gemini API; architecture, training data, and infrastructure details are deferred to the Gemini 3.5 Flash model card. Automated safety evaluations versus 3.5 Flash show a 5.45% reduction in multilingual safety violations, 1.35% reduction in text safety violations, no change on image safety, a 0.25% increase in unsupported refusals (lower is better), and a 3.31% tone regression, with human review judging most losses as false positives or minor; child safety and content safety passed release thresholds, Frontier Safety assessment (partly based on Gemini 3.1 Pro results) concluded the model is unlikely to reach any Critical Capability Levels including cyber CCL after additional testing, and known limitations include hallucinations, a knowledge cutoff of March 2026 (January 2025 in some domains), and occasional timeouts.

## Practical use

Provides the model's input/output specs (1M context, 64K output), distribution channels, safety comparison data versus 3.5 Flash (e.g., 5.45% lower multilingual violations), and Frontier Safety conclusions for model selection, compliance review, and risk assessment.

## Evidence and limitations

The report lists no concrete benchmark scores for reasoning, coding, or other evaluations, linking to external pages instead; safety results are automated (not human or red-team) and the improved evaluation sets are not directly comparable to earlier model cards, and Frontier Safety conclusions rely partly on indirect inference from Gemini 3.1 Pro.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-6-Flash-Model-Card.pdf)
