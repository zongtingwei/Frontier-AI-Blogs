# Booking.com and OpenAI personalize travel at scale

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-03-20

The blog describes how Booking.com integrated OpenAI's GPT models with its structured data (accommodations, pricing, inventory) and unstructured data like user reviews, launching an AI Trip Planner prototype in 10 weeks that supports open-ended travel requests in natural language and generates destination suggestions and itineraries. It later added Smart Filters (using GPT-4o mini to understand natural-language filters like 'sunset views'), Property Q&A (answering questions such as whether a crib is available), AI Review Summaries (summarizing thousands of reviews by themes like cleanliness and location), and Help Me Reply (auto-drafting host replies to guest messages with a reply score metric). Booking.com reports that the AI Trip Planner increased user dwell time, Smart Filters shortened search time, Property Q&A reduced customer service contacts, and review summaries improved booking decision efficiency.

## Practical use

Shows engineering approaches for connecting LLMs to existing ML infrastructure and business data, mapping natural-language queries to structured fields (dates, locations, inventory), and the rollout paths and early metrics for features like review summaries and smart filters.

## Evidence and limitations

Effect data is self-reported by Booking.com, which says it is still collecting long-term performance data and provides no specific quantitative magnitudes; the content is promotional in nature and feature descriptions reflect the state at time of publication.

[Source](https://openai.com/index/booking-com)
