---
article_id: 74eeb7c9fb20674fe6e2
source_content_hash: 5572a427e4dde6891dbebdc46c9b1f4b90820f701d8d8c37ce14dfc55273f0f3
source_summary_hash: 8a35598594cb27df6be95f0028aac96144928de41f465c5ca5e3bad4c5b4c1a8
generated_at: '2026-11-13T10:50:03+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: CUA processes raw pixel data to understand what’s happening on the
  screen
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:06+00:00'
  input_hash: e35a3bf24a22471f71346752b535c2ddb8f39aabe38739e5261d517e64d5f87b
---

# Computer-Using Agent

The article describes CUA, the model behind Operator, combining GPT-4o vision with reinforcement-learning reasoning to loop through screenshot perception, planning, and mouse/keyboard actions, performing digital tasks without specialized interfaces. OpenAI reported success rates of 38.1% on OSWorld, 58.1% on WebArena, and 87% on WebVoyager, and showed how prompt details affect reliability, plus layered safeguards against misuse, unintended actions, and web attacks.

## Practical use

Suitable for understanding how general GUI agents are implemented and benchmarked, and the design roles of environmental feedback, human confirmation, and safety monitoring.

## Evidence and limitations

Performance on complex computer tasks still trails humans, with frequent failures on unfamiliar interfaces and text editing; demos involve few trials, and success rates depend on prompts, tasks, and step budgets, so results do not generalize to arbitrary software.

[Source](https://openai.com/index/computer-using-agent)
