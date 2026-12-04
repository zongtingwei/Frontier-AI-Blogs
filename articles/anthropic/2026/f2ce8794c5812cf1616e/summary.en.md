---
article_id: f2ce8794c5812cf1616e
source_content_hash: 929b63b58f45ea16b4950220b12af36342d2fc1bad470ee023cd1a8b5b94f4c7
source_summary_hash: 376a658f5941dea9246ecb1f7e19bae95604bd3ec6f7897307ad353c9dec7477
generated_at: '2026-12-04T12:16:05+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: The security center is guidance, not a certification or a guarantee
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:05+00:00'
  input_hash: 73d8b204a7c772c31cee8e8094d1fac5b5382723b7c6832b389bb32f628989ea
---

# Claude Enterprise Security Center Available in Beta

The changelog says Claude Enterprise added a security center beta page in Organization settings, showing security settings for chat, Cowork, and Claude Code in one place and comparing them with Anthropic's configuration best practices. Each control displayed its current value, a recommended value where available, and a link to the setting. Owners and the Primary Owner could open the page, review it together with attestations, record each control's state and accept risks in one place, and download the page as a report for auditors. Organizations with the Compliance API could read the same results through the API.

## Practical use

The page supported centralized review of Claude security controls, documentation of reviews and risk-acceptance decisions, report export for auditors, and programmatic retrieval through the Compliance API.

## Evidence and limitations

At the time, the beta was limited to Claude Enterprise, page access was restricted to Owners and the Primary Owner, and API access required the Compliance API. The security center provided guidance, not certification or a guarantee of compliance with any law or standard.

[Source](https://claude.com/changelog/enterprise-security-center)
