---
article_id: 55ff14dc4213127df72a
source_content_hash: f40debe00ba656113342f9e7072cc3e10156481d269ea92e66a893f019fad66f
source_summary_hash: 452bbb1f9f39368ba272ff33dfffa6a3139f5a01f3d45e3ecd07463b89050d87
generated_at: '2026-12-16T03:47:03+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: built a conversational video and cricket-stat discovery assistant into
  JioHotstar
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:48:10+00:00'
  input_hash: f0900823f18f8e4880b0cee8fc8ef8a26a00ec71d022067ec16dbb00de478963
---

# JioStar's chief architect on AI discovery at 500M-user scale

In an OpenAI Executive Function interview, JioStar chief architect Vijay Seshadri describes building a voice-and-vision conversational assistant inside JioHotstar using the OpenAI API, supporting movie search, match clips, and cricket statistics. The assistant supports 15 languages, launched in roughly eight weeks, and serves over 500 million users with peak concurrent viewership of 72.5 million. The team designed around trade-offs of accuracy, latency, and cost, using a maker-checker pattern with an LLM-as-judge verifier, establishing guardrails before building evaluations, using domain experts to create seed datasets, and Codex to speed up generating test cases.

## Practical use

Offers an engineering reference for moving AI applications from demo to production: defining what the system won't answer, expanding evaluations through feedback loops, monitoring model performance in production rather than just P99 latency, and having executives track outcome metrics rather than input metrics like lines of code.

## Evidence and limitations

The content reflects the interviewee's self-reported experience and views from an Executive Summit interview, with no third-party verification; figures such as platform scale and the claim that over 60% of users use voice are JioStar's own reported numbers. The experience is based on their specific business context and may not generalize to other companies.

[Source](https://openai.com/index/jiostar-vijay-seshadri)
