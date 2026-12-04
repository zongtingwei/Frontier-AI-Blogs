---
article_id: ca260a09aa3144fae2f7
source_content_hash: 9e114729392642d10de6a4daae63a36cfe641034570ea250538033ae31c62b27
source_summary_hash: a37f5367b9b09a95400ae7ff4c1a03e9cde7c2724455aa90817bc4ed60201ac8
generated_at: '2026-12-04T12:15:54+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Claude Opus 4.5 is now deprecated and retires on the Claude API
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:55+00:00'
  input_hash: 08062982c73d6373575655ce742b996ac9cb47729237ccc3760f6a151582d558
---

# Claude Opus 4.5 Deprecation Schedule and Migration Requirements

The blog announced that Claude Opus 4.5 was deprecated and would retire on January 22, 2027 on the Claude API, Claude Platform on AWS, Claude Models on Google Cloud managed by Anthropic, and Microsoft Foundry. AWS listed May 23, 2027 for Amazon Bedrock. Once retirement occurred on a platform, requests to Opus 4.5 there would fail. Users needed to replace Opus 4.5 wherever they had configured it and ask administrators to change administrator-set models. On the Claude API, the request model was to change from claude-opus-4-5-20251101 to claude-opus-5-5. Other platforms used their own model IDs, and the migration guide listed additional changes to test before retirement.

## Practical use

This supports an inventory of model configurations, platform-specific retirement planning, API model-ID replacement, and pre-retirement compatibility testing.

## Evidence and limitations

Claude Models on Google Cloud managed by Google and Amazon Bedrock set their own schedules, so their dates could differ. Changing the model ID alone did not eliminate the need to test the other changes identified in the migration guide.

[Source](https://claude.com/changelog/claude-opus-4-5-is-deprecated)
