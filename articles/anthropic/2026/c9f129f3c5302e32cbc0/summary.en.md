---
article_id: c9f129f3c5302e32cbc0
source_content_hash: bbf2efbf47cc09fd26a5d44932d2f16c18b1c3730a189deaa5a0f6aa06267c40
source_summary_hash: e099b132d0f58caf1e71e0dcad9efa327281c982b93b2a4b2246d5cb28177894
generated_at: '2026-11-13T10:43:42+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: When we gave the agents access to gget virus, accuracy rose above 90%
  for all agents
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:17+00:00'
  input_hash: 3c6baf067a5aa129b49068852caaeb21c768273be045fd410794170e93b6878d
---

# Paving the way for agents in biology

Using NCBI Virus sequence retrieval, the article shows how biological data infrastructure affects agent reliability: VirBench contains 120 queries covering 40 pathogens, tested systems averaged 16.9% to 91.3% accuracy, and repeated runs produced different results. Adding gget virus, a deterministic tool that coordinates multiple interfaces and handles pagination and filtering, lifted all systems above 90% accuracy, up to 99.7%, and greatly reduced run-to-run variation. Case studies further show that missed sequences can change estimates of outbreak origin timing and analyses of antibody target region variation.

## Practical use

Offers a research reference for building biological data agents: wrap query semantics, complete pagination, metadata handling, and auditable logs into deterministic tools, and separately validate how retrieval results affect downstream analyses.

## Evidence and limitations

The results come from a specific virus database, query set, and model configurations, and cannot be generalized to all biological tasks. The antibody target analysis was not a therapeutic experiment, and near-100% retrieval accuracy does not make the full research workflow reliable.

[Source](https://www.anthropic.com/research/agents-in-biology)
