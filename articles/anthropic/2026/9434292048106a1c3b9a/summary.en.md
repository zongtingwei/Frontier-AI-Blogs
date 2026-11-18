---
article_id: 9434292048106a1c3b9a
source_content_hash: 1ef05ed617ea9626cf3b6fefee6a0723e236ab711c37c934288dd649041db5b6
source_summary_hash: 5e73f97fc33b97aa3adfdd534e278e7a7097dd10a4796b3909f5cc2cfb69df6c
generated_at: '2026-11-18T03:11:13+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Third-party platforms, such as coding agents and workflow automation
  tools, can let their end customers pay for Claude API usage
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-18T03:12:12+00:00'
  input_hash: d47fbce0f6636f310236cbd48e6dae98fd2c9831b95fd251af789185d69ace2d
---

# Linked billing on the Claude Platform

Claude Platform launched linked billing in beta: customers of third-party platforms (such as coding agents and workflow automation tools) can bill Claude API usage directly to their own linked Claude Platform organization without sharing API keys. Customers can set monthly spend limits and unlink at any time, and platforms can view per-customer request volume, token usage, and models used via the Console or the Usage and Cost Analytics API (beta). Supported platforms at launch included Asana, Linear, Ramp, Railway, Warp, Tines, and others.

## Practical use

Details the API-key-free billing option for third-party integrations, including setup (create an app in the Console and follow documentation), per-request payer selection, customer approval, and spend limits—useful for evaluating enterprise integration security and billing architecture.

## Evidence and limitations

The feature is in beta and the post reflects conditions at publication; details may change. Requests run within the platform's organization, so customer organization settings (e.g., IP allowlists, encryption keys, data retention policies) do not apply; platform commentary is self-reported, not independently verified.

[Source](https://claude.com/resources/articles/linked-billing-on-claude-platform)
