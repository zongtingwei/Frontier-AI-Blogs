---
article_id: 998b1f1de55c2b30aff6
source_content_hash: fff33f6242d8de205c0870619d1d014ce93e4ab84c24564097ab7038dbebc9ca
source_summary_hash: 08f1dcb38cab72ddf47b7bb8fe84bf70afc98218b965e14f8409cb3c82b08015
generated_at: '2026-11-16T15:51:40+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'The model has primarily been optimized for understanding and interacting
  with

  web browsers'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:40+00:00'
  input_hash: 710d8a8d6dac2b915f8c86c51119d9b6ae0287f120c178ed3b77a79b2732d0c0
---

# Gemini 2.5 Computer Use Model Card

The report describes the Gemini 2.5 Computer Use model, built on Gemini 2.5 Pro (06-2025) with post-training to improve UI control, primarily optimized for browser interaction. The model takes text prompts, screenshots, and prior actions as input and outputs UI actions (e.g., clicks, typing) as function calls. Benchmarks include Online Mind2Web (69.0% official, 65.7% by Browserbase), WebVoyager (88.9% official, 79.9% by Browserbase), Android World (69.7% by Google DeepMind), and OSWorld, outperforming the compared Claude Sonnet 4.5/4 and OpenAI's Computer Using Agent Model. The report covers three risk categories (prompt injection and adversarial misuse, benign-use mistakes, and sensitive/harmful content) plus mitigations such as confirmation requests for high-risk actions, runtime safety filtering, and blocking of illegal or dangerous sites.

## Practical use

Useful for understanding the model's capability boundaries, benchmark numbers and comparisons, and product-grade safeguards like user confirmation for high-risk operations, informing evaluation or integration of computer-use agents.

## Evidence and limitations

Some benchmark scores are self-reported, and computer-use evaluation is sensitive to environment and system instructions; OS control was not yet supported and OSWorld has no self-reported score. The model inherits hallucination, causal understanding, and complex reasoning limitations of the base model with a January 2025 knowledge cutoff; the report is dated October 7, 2025 and reflects only that point in time.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-5-Computer-Use-Model-Card.pdf)
