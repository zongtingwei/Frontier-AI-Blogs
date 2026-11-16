---
article_id: a144cef2d7f1c1df3ccc
source_content_hash: 1e99f1c7bab3b6df74df9b30e9fe331231852f594d16c59486904b9fc8c2d2de
source_summary_hash: 5d677960f6557c45c6a30dafb37b0f896c70e19d73a615f67b6637924663a1cc
generated_at: '2026-11-16T13:04:33+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Every five minutes, our cloud-based AI pulls a snapshot of the data
  center cooling system from thousands of sensors
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:04:33+00:00'
  input_hash: 41be4e3e0c443286b8071f20a3d590cf02a6460b7dff2c70e304dcbea2705332
---

# Safety-First AI for Autonomous Data Center Cooling

Google and DeepMind describe a cloud-based AI system that directly controls data center cooling. Every five minutes it reads thousands of sensor values, uses deep neural networks to predict the effects of possible actions, and executes them only after safety constraints and local controls verify them; operators can exit AI control at any time. The blog reports average energy savings of about 30% after several months, with performance improving from a 12% improvement at launch to about 30% over nine months.

## Practical use

Useful as a reference for closed-loop industrial AI design, including uncertainty filtering, two-layer safety verification, human override and constrained optimization.

## Evidence and limitations

The energy figures come from Google data centers and the company’s report; the system operates within deliberately narrow boundaries, so the results cannot be directly generalized to other industrial settings.

[Source](https://blog.google/innovation-and-ai/infrastructure-and-cloud/global-network/safety-first-ai-autonomous-data-center-cooling-and-industrial-control)
