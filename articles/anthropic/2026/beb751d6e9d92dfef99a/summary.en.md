---
article_id: beb751d6e9d92dfef99a
source_content_hash: f69ae629c4735f3b028366a52173a8d0e617d6e151843be8083cca62f346347a
source_summary_hash: 9a65d64be7471ca45a4fa4201e4f41210c2ebb70cdbd6e430730320714b70646
generated_at: '2026-12-04T12:15:55+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: The change reaches chats gradually, and existing chats can switch later
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:56+00:00'
  input_hash: 2ecfedf9e3966498c7c8f122a6b0ab407f5f49a1231cc2f26534b5a07099d4a8
---

# Claude Enterprise Analytics API Changes Session Counting

The blog reports that the Claude Enterprise Analytics API now counts a chat in Chat and Cowork unified as a session from the first time each UTC day that Claude successfully runs a Bash command or creates or edits a file in that chat, until the day ends. The old rule counted a chat after it entered a Cowork cloud sandbox where Claude runs code, including on later days. The gradual change can raise or lower session, message, user-activity chat, and other counts, and some spend for skills not made by Anthropic can be omitted.

## Practical use

This helps administrators interpret metric fluctuations around the rule change and use the release note to check each affected field rather than treating count changes as direct evidence of changed usage.

## Evidence and limitations

Existing chats may switch later than new ones and retain the old rule until they switch. Earlier activity is not recounted, the API does not identify which rule counted a chat, and some reported skill spend can be lower; the release note lists the affected fields.

[Source](https://claude.com/changelog/analytics-api-session-counting)
