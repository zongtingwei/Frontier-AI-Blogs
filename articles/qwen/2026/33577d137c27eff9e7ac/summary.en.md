---
article_id: 33577d137c27eff9e7ac
source_content_hash: c67493f0de91eb7cea759db09b0bf2e52477d22c8a1a3d4bd10e11098ec24078
source_summary_hash: 21787fa7f10d1e77a7feb1618f08778c713ae15c6dad075c2c7c1502b2b3fafe
generated_at: '2026-11-16T07:19:22+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We ran five complete episodes for each of 18 models.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:20:23+00:00'
  input_hash: 66a3c753d448095f7ae59e7834780910ece7c8a97e076d8ac1ba6e6de9e16afa
---

# E-Commerce Bench: Seven-Dimension Agent Evaluation of Long-Horizon E-Commerce Operations

This post introduces E-Commerce Bench, built in collaboration with Taotian Group: agents simulate running a business for 365 days with 100,000 yuan in starting capital, making decisions under time, inventory, and cash settlement constraints, and are scored across seven dimensions. The environment uses anonymized platform data, a deterministic demand model, and a bargaining kernel, with the LLM only converting supplier decisions into dialogue. Official results from 5 runs each of 18 models show 10 bankruptcies out of 90 runs; GPT-5.6 Sol achieved the highest end-of-year assets but ranked 16th in fraud resistance, and in repeated-procurement analysis only Qwen3.8-Max-Preview showed clear signs of long-term learning.

## Practical use

Useful for testing an operating agent's cash flow management, bargaining, fraud resistance, and experience reuse; the separation of a deterministic economic kernel from dialogue rendering also offers a reference for building reproducible long-horizon task evaluations.

## Evidence and limitations

Results come from simulated operations under specific rules and the official evaluation, with only 5 runs per model, so they cannot directly represent real-world business returns. The long-term learning conclusion rests mainly on changes in repeated-procurement pricing and supplier choice, and cannot be generalized to learning ability across all tasks.

[Source](https://qwen.ai/blog?id=e-commerce-bench)
