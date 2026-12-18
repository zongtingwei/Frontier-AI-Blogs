---
article_id: aec2fcecd95ebb499e08
source_content_hash: 8e21245addbfd208dcdb0caa6c8a3d69028e32cf765df653721c691394eece63
source_summary_hash: d9984abc6d3f290c30c3853e4e2de0e5eb743d505024bdb8c3ba9b457cac056e
generated_at: '2026-12-18T01:59:23+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We’re releasing the 774 million parameter GPT‑2 language model after
  the release of our small
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:43+00:00'
  input_hash: 0c9f71d4e539a3eefedda9600e362407ac6ed3e5cd39af02e39d087640e2b1cc
---

# GPT-2: 6-Month Follow-Up

OpenAI released the 774M-parameter GPT-2 model after previously releasing the 124M and 355M versions, along with an open-source legal agreement for inter-organization model sharing and a technical report on coordinating release norms with the AI research community. The post summarized three lessons: coordinated staged release is difficult but feasible, with several organizations replicating GPT-2 and adopting similar staged releases; a Cornell collaboration found 72% of participants in one group judged GPT-2-generated articles credible, close to the 83% for real New York Times articles; and detection is non-trivial, with current ML detection methods achieving only just over 90% accuracy, which fine-tuning further reduces, while deployment-grade detection may require 99.9%–99.99% accuracy. OpenAI also listed research directions with four partners (Cornell, Middlebury CTEC, University of Oregon, University of Texas at Austin) and stated at the time that it planned to release the 1558M model months later.

## Practical use

Useful for understanding staged responsible-release strategies for large models, the design of model-sharing agreements, and specific evidence such as synthetic-text persuasiveness experiments and detection accuracy figures, informing AI release norms and misuse detection plans.

## Evidence and limitations

This is an official 2019-era report; release status of the 774M and 1558M models and the technical conclusions reflect conditions at the time and do not represent current availability. Detection accuracy and persuasiveness figures come from small-scale experiments and collaborations of that period with limited samples and conditions, and cannot be directly generalized to other models or settings; the 1558M release plan was a statement at the time and may have changed with later research.

[Source](https://openai.com/index/gpt-2-6-month-follow-up)
