---
article_id: 19e00d7720cfa5f12d16
source_content_hash: fcefa8cbdf7cac18c42e43c8e8d9fa2f988b7ad4f649ed5cffc815bb7a11329f
source_summary_hash: 125b46e03f3f8c1cd35cc6d429e8ec448c4c3f469723bece34071af8c1805e64
generated_at: '2026-11-13T10:53:10+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: users were 12x more likely to say that DALL·E images included people
  of diverse backgrounds
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:54:54+00:00'
  input_hash: 53003bb0d77dbd205028ec30ab150efd71e53cf39e4b6b287a03686aa1ab803b
---

# Reducing bias and improving safety in DALL·E 2

The post describes a then-deployed system-level technique to increase the diversity of depicted people when prompts mention a person without specifying race or gender. OpenAI's internal evaluation reported users were twelve times more likely to say generated images included people of diverse backgrounds; the post also covers declining uploads of photorealistic faces, restricting generations of public-figure likenesses, and improved content filtering with automated and human monitoring.

## Practical use

A case study in mitigating image-generation bias, useful for distinguishing system-level interventions, user-perception metrics, and other safety measures.

## Evidence and limitations

The 12x figure reflects user judgments in an internal evaluation, not demographic-distribution matching or bias elimination; the post discloses no evaluation samples or technical details, and the restrictions were policies at the time.

[Source](https://openai.com/index/reducing-bias-and-improving-safety-in-dall-e-2)
