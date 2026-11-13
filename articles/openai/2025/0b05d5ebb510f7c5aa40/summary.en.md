---
article_id: 0b05d5ebb510f7c5aa40
source_content_hash: 2fd8a685eee418b99a30c0e5d48f77b117a0c691d8a6a8c3415207dca15e39b2
source_summary_hash: b393757789f5d36f52ce94b59fda4ba51643f0a68035c5f5e0484514e843c060
generated_at: '2026-11-13T10:56:15+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'This approach is what the team calls **context engineering**: assembling
  the right evidence *before* generation begins.'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:56:16+00:00'
  input_hash: 0918bcacd3992a66dba0cfdc5873364691016c8d18ab28b6428cf1acce557cf0
---

# Consensus uses GPT-5 and the Responses API to turn weeks of research into minutes

Consensus built a Scholar Agent using GPT-5 and the Responses API, splitting literature research into four agent roles: planning, retrieval, reading, and synthesis. The system organizes papers, metadata, and key findings into a traceable evidence package before generation, and declines to answer when no research meets its quality threshold. The team reports that in early evaluations GPT-5's tool calling and planning were more stable, and the product has been extended to clinical evidence retrieval.

## Practical use

Offers an architecture reference for literature research assistants, especially role decomposition, pre-generation evidence assembly, citation traceability, refusal conditions, and cross-agent evaluation.

## Evidence and limitations

The speed, reliability, and model comparison claims come from a vendor case study, and the text does not provide full evaluation design. The medical retrieval feature does not constitute clinical efficacy validation, and agents for tasks like experiment reproduction remain future directions.

[Source](https://openai.com/index/consensus)
