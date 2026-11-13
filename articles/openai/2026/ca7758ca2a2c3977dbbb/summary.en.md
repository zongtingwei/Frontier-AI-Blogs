---
article_id: ca7758ca2a2c3977dbbb
source_content_hash: 7fdab38106433d9dc939639319be3272587ee7c6467d4802d0a6d6814ae0b4b1
source_summary_hash: abaeb98eceed80bfc8c51470165d53dd686616ff4d49943502e916499e7f63f2
generated_at: '2026-11-13T10:46:23+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Once this setting is off, new conversations still appear in chat history
  but are not used
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:57+00:00'
  input_hash: e18d589976f21f490a79c4e1c76c69929ade0e2c6fa865b5fe7c13277a0f3476
---

# How ChatGPT learns about the world while protecting privacy

The article explains that ChatGPT training uses publicly available information, information obtained through partnerships, and data provided by users, and describes a Privacy Filter used across multiple training stages to identify and mask personal information. Per the explanation at the time, turning off 'Improve the model for everyone' keeps new conversations in history but excludes them from training; temporary chats stay out of history, create no memories, are not used for model improvement, and are deleted after 30 days retained for safety purposes. The article also covers memory management, data export, and privacy request channels, and acknowledges models may incorrectly output personal information.

## Practical use

Helps readers distinguish among the different controls—training use, chat history, memory, and temporary chats—and learn how to request action on inaccurate or inappropriate personal information.

## Evidence and limitations

This is official policy and product documentation at the time, not an independent privacy audit; the filter's advantages are only backed by internal evaluations with no metrics provided in the text, and it is not a guarantee that personal information will never leak.

[Source](https://openai.com/index/how-chatgpt-protects-privacy)
