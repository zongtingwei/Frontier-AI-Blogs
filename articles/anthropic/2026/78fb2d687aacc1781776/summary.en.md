---
article_id: 78fb2d687aacc1781776
source_content_hash: f6f6913648b148d8ecd8e66a97047d452c8be0204f78f7b27650d5752cab8f58
source_summary_hash: c373bfa0b482446ceb52317491b6595f58ce3d26b93ff3f12b818912296f8152
generated_at: '2026-12-13T12:40:37+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Claude in Chrome is now generally available on every paid Claude plan
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:53+00:00'
  input_hash: 3f1ddb8f600f1cd4a78a89cc57ac7524925c41cccebf65b3ce490cd8cac3d934
---

# Claude in Chrome Is Generally Available: In-Browser Automation and Prompt Injection Defenses

The blog announces that Claude in Chrome has moved from pilot to general availability for all paid Claude plans. The extension can view pages across tabs, read and write text, click links, fill in forms, and perform autonomous actions. Safety measures include adversarial training against prompt injection attacks, a probes classifier that scans tool results, and a safety classifier that checks whether actions match the user's request before execution. Official evaluations report that with probes and the safety classifier in place, attack success rates dropped to 0% for Sonnet 5, Opus 5, and Mythos 5, 0.3% for Fable 5, and 16.7% for Opus 4.5.

## Practical use

Explains the extension's feature scope, autonomous operation mode, and enterprise domain-control configuration, along with Anthropic's specific descriptions of its prompt injection defenses and attack success rate evaluation data.

## Evidence and limitations

The evaluation figures are Anthropic's self-reported results from its internal harness and red-team attack library; attack success rates are based on model versions current as of November 2025. The blog acknowledges that prompt injection remains an evolving threat, and all successful attacks were manually confirmed low-severity scenarios. At the time, the tool did not support other Chromium browsers or mobile devices.

[Source](https://claude.com/resources/articles/claude-in-chrome-generally-available)
