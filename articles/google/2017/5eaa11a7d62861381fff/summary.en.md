---
article_id: 5eaa11a7d62861381fff
source_content_hash: faadb954b565545bd8ecbec439aa0de8abe4f220c8bc7f1cfbeeb9302b705ea7
source_summary_hash: 2080ed88560a34881dd9c65428671d37235279342ccdaa9c413760f7b09220cd
generated_at: '2026-11-16T12:47:33+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: three independent shards of the full system in different datacenters
  spread over four countries and two continents
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:47:33+00:00'
  input_hash: 0f52ee2b7103c924e2cff017cc16f8d82d0460f28b482b65d6736afea048c99d
---

# How British Charity Comic Relief Processed Millions of UK Pounds in Seven Hours on Red Nose Day

The blog describes how, during the 2017 Red Nose Day, Comic Relief ran its donation-processing systems on Pivotal Cloud Foundry hosted on Google Cloud Platform via technology partner Pivotal. The event anticipated peaks of up to 300 donations per second, nearly a million total donations, and 100,000 concurrent web sessions, ultimately raising over £73 million. The architecture used horizontally scalable, stateless microservices with three independent shards across datacenters in four countries on two continents, DNS-based traffic balancing, and an eventually consistent design so donations could continue despite multiple failures.

## Practical use

A concrete high-concurrency charity donation system case study; useful for its practices in multi-shard redundancy, eventual consistency, and multi-cloud deployment (the app ran on a private datacenter and three public clouds over five years without code changes), plus Pivotal Cloud Foundry deployment experience on GCP.

## Evidence and limitations

Figures and architecture come from an interview with Pivotal's engineering director and vendor self-reporting; the fundraising total is a post-event tally. Performance claims are experience sharing, not independent benchmarking.

[Source](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/how-british-charity-comic-relief-processed-millions-uk-pounds-seven-hours-red-nose-day)
