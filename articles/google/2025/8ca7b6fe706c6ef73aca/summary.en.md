---
article_id: 8ca7b6fe706c6ef73aca
source_content_hash: bc7f7ab0d05b61719c3c2591f46c96787b33b71d69289ef52dc1ab8ee89022c2
source_summary_hash: 58729861f44204312a9ba05aa91b593f3ca916227bb82c2179ad918bd99caf07
generated_at: '2026-11-16T11:13:00+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Producing Gemma Scope 2 involved storing approximately 110 Petabytes
  of data
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:13:00+00:00'
  input_hash: 31ed5e06d618209536deaeab317fd8e201095a160a25b955b1d9974a29846328
---

# Gemma Scope 2 releases interpretability tools for Gemma 3

The blog announced Gemma Scope 2 as an open suite covering every Gemma 3 size from 270M to 27B parameters. It combined sparse autoencoders and transcoders across model layers, added skip-transcoders and cross-layer transcoders for multistep computations, used Matryoshka training, and included tools for chat-tuned models to study jailbreaks, refusals, and chain-of-thought faithfulness. Production involved approximately 110 petabytes of stored data and more than one trillion total trained parameters, with intended uses including behavior debugging, agent auditing, and safety-intervention research.

## Practical use

The suite offers layer-wide resources for examining learned concepts, multistep computation, and discrepancies between communicated reasoning and internal states in Gemma 3.

## Evidence and limitations

Coverage was limited to Gemma 3, and the tools were not trained on the cited 27B C2S-Scale model. Interpretability access alone does not demonstrate reliable prevention of jailbreaks, hallucinations, sycophancy, or agent risks.

[Source](https://deepmind.google/blog/gemma-scope-2-helping-the-ai-safety-community-deepen-understanding-of-complex-language-model-behavior)
