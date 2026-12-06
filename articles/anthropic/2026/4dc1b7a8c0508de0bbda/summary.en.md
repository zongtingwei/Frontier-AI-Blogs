---
article_id: 4dc1b7a8c0508de0bbda
source_content_hash: 1d81c5a460b101966975ddeab1cda74db225eb862b91e4f3c8c4e6ef63115a07
source_summary_hash: ce0d78d06c0a0882a482009b1cbe95c6909eb4b658bdbf2cedb6ff49ba5c91d7
generated_at: '2026-12-06T00:41:14+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: These findings do not affect NIST’s post-quantum standards and they
  aren’t an immediate threat to the public.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-06T00:47:58+00:00'
  input_hash: 4f023264c35eb8871314e9083d1307ed7a850a10578f81f352b1a2d4a1914a68
---

# Anthropic and OpenAI joint statement: Cryptographic weaknesses and post-quantum migration plans

The companies said they had independently discovered longstanding weaknesses in the mathematics underlying some internet cryptography while testing unreleased models; the findings did not affect NIST’s post-quantum standards and posed no immediate threat to the public at the time. Both had reported the findings to the U.S. government and consulted on disclosure arrangements, and had moved their planned post-quantum migration forward to the first half of 2027, with critical systems scheduled to transition earlier. At the time, they had restricted access to the findings and strengthened safeguards for highly capable models, and were adding protections to commercial and internal models to prevent assistance in developing new attacks on widely used cryptography.

## Practical use

The statement outlines the companies’ cryptographic risk disclosure and system migration arrangements at the time, providing a reference for organizations discussing post-quantum migration priorities and model safeguards.

## Evidence and limitations

This joint company statement did not disclose the specific affected algorithms, discovery methods, or exact discovery timeline, so it does not support an independent assessment of attack feasibility; the migration dates were plans, not completed results. The statement explicitly said these weaknesses were unrelated to Anthropic’s recent paper on lattice-based cryptography.

[Source](https://www.anthropic.com/news/joint-statement-cryptography)
