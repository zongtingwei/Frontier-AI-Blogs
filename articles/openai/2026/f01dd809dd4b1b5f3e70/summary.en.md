---
article_id: f01dd809dd4b1b5f3e70
source_content_hash: afd4f3994320c4a6a6c5eda0da9f45c40f24fcea5f1d10fd6fb504f49744d798
source_summary_hash: e8414fc74780e98dc8115202f12953996e6a39cb685a34911e32ccb4ec732f93
generated_at: '2026-11-13T10:56:02+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Start in your own words, review the response, and use follow-up messages
  to shape the result.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:19+00:00'
  input_hash: 58e39cbbc16925a6e5f18bdd38562dd523a038bca064307ad6805f0d2935be28
---

# Prompting

Using a framework of goal, context, output, and boundaries, the article advises describing the desired result first, then adding materials, format, and key constraints that affect the answer, refining via follow-up messages. It distinguishes ordinary chat, multi-source ChatGPT Work tasks, and Codex development work, with examples covering code understanding, bug fixing, testing, UI prototyping, and code review. It also describes the then-current ways to steer tasks mid-flight and queue them, emphasizing that important outputs should be checked and actions like sending or publishing should have explicit approval requirements.

## Practical use

Readers can use it to write acceptance-ready task specifications: specify sources and deliverables, keep important constraints, and provide reproduction steps and verification criteria for code changes.

## Evidence and limitations

The examples are operational guidance and do not prove that any prompting framework guarantees correct results; plugins, shortcuts, work modes, and context access all depend on product interfaces and permissions.

[Source](https://learn.chatgpt.com/docs/prompting)
