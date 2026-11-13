---
article_id: 3fe372fb2e8166f0e814
source_content_hash: 87dfcd9aedc0dc12829666b87c7eee54e44c4f6b3d91e47c36bd09deff871313
source_summary_hash: 595ce3e0bf91bd530f4defc7ce885484ce40a1b2c812df7aa712553b05ed1cd9
generated_at: '2026-11-13T10:44:03+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Cloudflare runs automated checks on these proposals, and its team reviews
  them before sharing them with customers.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:45+00:00'
  input_hash: f64fc140a4c36901caff7b9c267ce8204094fd9e45c92cdadc09f39c167bfd4a
---

# Cloudflare links vulnerability discovery to defense with OpenAI

The article describes Cloudflare's early-access security service, which uses Daybreak models to investigate customer-authorized code and then ranks risk by combining live traffic, security signals, and validation results, proposing code patches or custom WAF rules. Proposals pass automated checks and team review before customers decide whether to implement them, linking source-code issues to actual exposure in production. A Codex engineering case is also cited for efficiency gains: Cloudflare says four developers rebuilt a product in three days for $1,100 in token costs, while further staffing needs are the owner's estimate.

## Practical use

It shows how code-level vulnerability analysis, production reachability, interim protections, and human approval can be connected into one workflow, useful for designing security operations and AI-assisted development processes.

## Evidence and limitations

The security service is in early access, with no independent detection rates or attack-reduction data provided. The engineering efficiency figure comes from a single customer case and counterfactual estimation; token costs do not represent total project cost, and network-wide blocked traffic cannot be attributed to Daybreak.

[Source](https://openai.com/index/cloudflare-cyber)
