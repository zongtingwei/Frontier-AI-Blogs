---
article_id: 3f74f0c4d15c0fd10bed
source_content_hash: 3a1bc95aff97a3c9709d4c6497447e4436a10ca5215229a524022b1517b9ec67
source_summary_hash: b6f448095615f876e53cc7b99a48818d2f9b806e7b1af55d77729249deb8e6fb
generated_at: '2026-11-13T10:52:08+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We send the message text to the LLM Judge via the API.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:00+00:00'
  input_hash: 51a1a62402b90e904fe6f5340251d39e48fe0ab0c738730117ff991a609e4d57
---

# MagicSchool on building a safety layer for millions of student conversations

The interview describes MagicSchool using Haiku 4.5 as a moderation judge, with custom prompts to detect self-harm or psychological distress signals in student messages, screening 8–10 million messages per month in real time. The company reports false positives dropped to roughly one-third of prior levels and stresses that fewer false alarms helps maintain teacher trust in alerts. When a message is flagged, teachers receive in-app alerts, a separate student-facing tool provides a response, and follow-up handling depends on district policy; the platform also runs red-teaming and continuous automated evaluation.

## Practical use

Offers a reference for designing risk moderation in education platforms: clarifying moderation goals, iterating prompts on real and edge cases, and separately designing alerting, student-facing responses, and school-side human workflows.

## Evidence and limitations

The false-positive improvement is company self-reported; baseline false-positive rates, recall, and detailed evaluation samples are not disclosed, so reduced missed-detection risk cannot be confirmed. The system identifies risk signals and is not evidence of clinical diagnosis or intervention efficacy; after-hours human review arrangements vary by school.

[Source](https://claude.com/customers/magicschool-qa)
