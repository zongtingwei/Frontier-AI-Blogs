---
article_id: 2faaffb2fdc9e3f2d067
source_content_hash: f736691e15e98af102149e4093b81fbc768ac4ccd9279c06c78cc0e85dc03281
source_summary_hash: e65d1b419040c443ab97c69238b5bf285d76960cb2d5a2e1f9558d49f5729865
generated_at: '2026-12-18T01:58:50+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: By integrating its data systems with OpenAI’s LLMs, Booking.com delivers
  smarter search
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:23+00:00'
  input_hash: 380f8b62a2f28d67dcfc0aaf5b8d3be3088d425c64a4dc906306dd181dad18ec
---

# Booking.com and OpenAI personalize travel at scale

The blog describes how Booking.com integrated OpenAI's GPT models with its structured data (accommodations, pricing, inventory) and unstructured data like user reviews, launching an AI Trip Planner prototype in 10 weeks that supports open-ended travel requests in natural language and generates destination suggestions and itineraries. It later added Smart Filters (using GPT-4o mini to understand natural-language filters like 'sunset views'), Property Q&A (answering questions such as whether a crib is available), AI Review Summaries (summarizing thousands of reviews by themes like cleanliness and location), and Help Me Reply (auto-drafting host replies to guest messages with a reply score metric). Booking.com reports that the AI Trip Planner increased user dwell time, Smart Filters shortened search time, Property Q&A reduced customer service contacts, and review summaries improved booking decision efficiency.

## Practical use

Shows engineering approaches for connecting LLMs to existing ML infrastructure and business data, mapping natural-language queries to structured fields (dates, locations, inventory), and the rollout paths and early metrics for features like review summaries and smart filters.

## Evidence and limitations

Effect data is self-reported by Booking.com, which says it is still collecting long-term performance data and provides no specific quantitative magnitudes; the content is promotional in nature and feature descriptions reflect the state at time of publication.

[Source](https://openai.com/index/booking-com)
