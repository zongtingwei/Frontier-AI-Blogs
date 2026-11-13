---
article_id: 24bc39ed487b311108ae
source_content_hash: e596bb3f807219327c92c4cf09ddfaea424823786fadb6fcaa173fc611bde7e4
source_summary_hash: 3ff58670815611c96bd4e5c3ff869923537adf53b49db130c5da5171776d7f67
generated_at: '2026-11-13T10:47:05+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We developed mitigations for these three major classes of safety risks
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:06+00:00'
  input_hash: b377e68ee221ae1a4804289bb41ae7e14bd874ad5e32f2a30e5903ff4fa2364a
---

# Operator System Card

The system card describes Operator's research-preview computer-use capabilities, plus red-teaming and layered protections around harmful tasks, operational errors, and prompt injection. OpenAI reports persuasion risk as medium and the other three frontier risks as low; after mitigations, the model showed a 23% prompt-injection susceptibility rate in specified tests and a 92% recall rate for critical-action confirmations. A follow-up API addendum emphasizes isolated execution and developer oversight, and notes that reliability outside browser environments remains limited.

## Practical use

Serves as a reference for risk modeling of computer-use agents, with transferable practices including task and action tiering, confirmation of critical steps, oversight modes, and independent injection monitoring.

## Evidence and limitations

The ratings and percentages come from specific internal evaluations and constrained red-teaming, and do not represent safety guarantees in real-world settings. The bio-risk tool evaluation is not wet-lab validation, and unknown attacks and operational errors can still occur.

[Source](https://openai.com/index/operator-system-card)
