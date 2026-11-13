# MagicSchool on building a safety layer for millions of student conversations

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

The interview describes MagicSchool using Haiku 4.5 as a moderation judge, with custom prompts to detect self-harm or psychological distress signals in student messages, screening 8–10 million messages per month in real time. The company reports false positives dropped to roughly one-third of prior levels and stresses that fewer false alarms helps maintain teacher trust in alerts. When a message is flagged, teachers receive in-app alerts, a separate student-facing tool provides a response, and follow-up handling depends on district policy; the platform also runs red-teaming and continuous automated evaluation.

## Practical use

Offers a reference for designing risk moderation in education platforms: clarifying moderation goals, iterating prompts on real and edge cases, and separately designing alerting, student-facing responses, and school-side human workflows.

## Evidence and limitations

The false-positive improvement is company self-reported; baseline false-positive rates, recall, and detailed evaluation samples are not disclosed, so reduced missed-detection risk cannot be confirmed. The system identifies risk signals and is not evidence of clinical diagnosis or intervention efficacy; after-hours human review arrangements vary by school.

[Source](https://claude.com/customers/magicschool-qa)
