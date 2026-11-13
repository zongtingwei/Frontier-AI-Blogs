---
article_id: 2c827cba158d2f26e6e9
source_content_hash: ac85fb2c08757a0684f5083176be81d0980f270dd24f9af6dd2396986c3628e1
source_summary_hash: 6badfd005b96db960fb408a2b58bcf53835735047c429b1d948efed33e6982d6
generated_at: '2026-11-13T10:46:17+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The fluid has a smooth force applied to it, and its energy remains
  finite
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:04+00:00'
  input_hash: db7a819a277bf7dc7d250709bf7c04be9512ba41070e242dfbce2fb3b80dd6e9
---

# On the Navier–Stokes Millennium Prize Problem

OpenAI reports that an internal model-driven multi-agent system produced an analytical proof with a Lean formalization, claiming that a three-dimensional incompressible fluid initially at rest and smooth can form a singularity in finite time under a smooth external force while keeping finite energy. The result is said to correspond to formulations C and D of the official problem. The group that found the solution involved roughly 10,000 concurrent agents and took about 88 hours, followed by GPT-6 Astra completing formalization and verification in an additional 17 hours.

## Practical use

A case for studying large-scale multi-agent mathematical exploration, integration of staged results, and division of labor in formal verification, clarifying that the claimed result concerns the forced equations setting.

## Evidence and limitations

The text is an official result announcement without the full proof, Lean code, or independent mathematical review, so the problem cannot be considered publicly verified as solved on this basis alone. The forced Navier–Stokes result must be distinguished from the unforced Euler result also described in the article.

[Source](https://openai.com/index/navier-stokes-solution)
