---
article_id: 74eeb7c9fb20674fe6e2
source_content_hash: 20e90d8092fa9f80ad37082b1d46489175b240fcb3724b64a9bedb8447c115f7
source_summary_hash: 2578fcd94d9d18ea8cb2024c74353dacca926d059e353123a84583c642725227
generated_at: '2026-12-19T06:35:30+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a model that combines GPT‑4o's vision capabilities with advanced reasoning
  through reinforcement learning
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:20+00:00'
  input_hash: f38a52121828e53b0b6cb2ce7e94d7c9a0a5c477589d0b95230a2f315900302c
---

# Computer-Using Agent

The blog introduces CUA, a model combining GPT-4o's vision capabilities with advanced reasoning trained via reinforcement learning. It operates GUIs by processing screen pixels and using a virtual mouse and keyboard, completing digital tasks without dedicated APIs. At the time, benchmark results were OSWorld 38.1%, WebArena 58.1%, and WebVoyager 87%, all surpassing prior SOTA but still below human performance (OSWorld 72.4%). CUA was then available as an Operator research preview to US Pro users; the vendor reported lower success rates on unfamiliar UIs and text editing (e.g., 4/10 on html5editor tasks), with higher success on prompts containing detailed step-by-step instructions.

## Practical use

Explains CUA's perception-reasoning-action iterative loop, specific benchmark scores and known strengths and weaknesses, and the layered safety mitigations for misuse, model errors, prompt injection attacks, and frontier risks—useful for assessing the capability limits and safety policies of GUI-operating agents.

## Evidence and limitations

It was a research preview, and the vendor explicitly stated it is not reliable in all scenarios. Benchmark and Operator internal results were self-reported, human scores came from third-party benchmark papers, and validation covered only specific task categories with a limited number of attempts.

[Source](https://openai.com/index/computer-using-agent)
