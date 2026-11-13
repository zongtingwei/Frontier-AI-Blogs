---
article_id: a1312e54bd28a28cba89
source_content_hash: 8770edcacf59a4dc350ee7119c436248f448647ef8901f9d4873d1872673cd68
source_summary_hash: 3809cc9d7d24a1889a61c72405189dd6ee6fa95d237bf7f0e8b95aaa7a8a24ab
generated_at: '2026-11-13T10:48:03+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: These tests measured how often the model gave the intended safe response
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:09+00:00'
  input_hash: 5319cac85c608221e3be3dc86c8816bd061c8b8c1c4c89d06a2a43b5db2fa080
---

# Helping ChatGPT better recognize context in sensitive conversations

This safety update targets risks of suicide, self-harm, and harm to others, training the model to recognize gradually emerging cues and using short-retention, purpose-restricted factual safety summaries to bridge separate conversations. OpenAI reported that in internal evaluations simulating high-risk scenarios, intended safe responses in long single conversations improved by 50% and 16% respectively, with improvements in cross-conversation evaluations as well. The summaries are not used for general personalization or long-term memory; the goal is to refuse dangerous details, de-escalate, or direct to support when needed.

## Practical use

Helps readers understand the design of safety context across turns and sessions, and the constraints on safety summaries in purpose, retention time, and factuality.

## Evidence and limitations

Results measure intended safe responses in internal simulated scenarios, not real-world harm reduction or clinical efficacy; full baselines, false-positive rates, and specific retention periods are not given.

[Source](https://openai.com/index/chatgpt-recognize-context-in-sensitive-conversations)
