---
article_id: 515ee85aebcd46720e0a
source_content_hash: 097d8eadc3b9916b47c145dd266d6d19fd52adc7018e3f617f0ca5f8dcdee3d1
source_summary_hash: 41f0441b8f4df73809b44519c5d7ff39797be81d617981dfad919aeed247f47d
generated_at: '2026-12-04T12:17:06+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Turning it on takes effect right away and also turns on audit logging
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:06+00:00'
  input_hash: d691dd44f631ff83180f57feeb431f7c477600be9c3920222f80b32cb7cc2350
---

# Self-serve activation for the Compliance API

Admins of eligible standalone Claude API or Claude Platform on AWS organizations could enable the generally available Compliance API themselves from the Compliance page in Claude Console, without contacting their Anthropic account team. Activation took effect immediately and also enabled audit logging; a new Admin API key then had to be created on the Claude API because only keys created after activation could read the Activity Feed.

## Practical use

It lets administrators configure the compliance interface and audit logging themselves and clarifies the required key-creation sequence for reading activity records.

## Evidence and limitations

Self-serve activation was restricted to eligible organizations of the specified types. Reading chats, files, and projects also required a Claude Enterprise organization, and the eligibility review process is not explained.

[Source](https://claude.com/changelog/compliance-api-self-serve)
