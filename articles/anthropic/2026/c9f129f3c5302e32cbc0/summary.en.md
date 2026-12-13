---
article_id: c9f129f3c5302e32cbc0
source_content_hash: 54483ac604c9b0f56725ef762995f5571d8b744669773de125c4cb0dba659454
source_summary_hash: a720182d5afb16d34c1f7f8f0fb08281fc9161818101c8fe053397ee34ae58be
generated_at: '2026-12-13T12:45:25+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: accuracy rose above 90% for all agents, peaking at 99.7% for GPT-5.5
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:45:28+00:00'
  input_hash: 08f47558bc634c949e4a32fe398fde293b67310c6a450b1f0ee0ff33c5afa178
---

# Paving the way for agents in biology

The blog describes using the VirBench benchmark (120 virus sequence queries, 40 pathogens, human-verified true counts) to test how reliably agents such as Claude, Biomni OSS, Edison Analysis, and GPT retrieve sequences from NCBI Virus. Mean accuracy ranged from 16.9% to 91.3%, with high run-to-run variance within the same model, affecting downstream conclusions such as phylogenetic tree TMRCA estimates and therapeutic antibody epitope analysis. Working with NCBI researchers, the team built a deterministic retrieval tool, gget virus, after which all agents exceeded 90% accuracy (peaking at 99.7%) and run-to-run variability was largely eliminated; the authors argue biological databases should design infrastructure treating agents as users at scale.

## Practical use

Helps readers understand the specific failure modes of AI agents in biological data retrieval (missed results, filtering errors, metadata ambiguity, mid-run truncation on large result sets) and the approach of replacing model self-navigation with deterministic tool layers in scientific workflows, with direct relevance to building research agent pipelines and database interface design.

## Evidence and limitations

The conclusions rest on the VirBench evaluation of 120 queries and example analyses such as Ebolavirus, not wet-lab or clinical validation. The blog notes that gains from tools like gget virus may approach zero as models improve, so their long-term necessity is author speculation; the 2026 outbreak data cited reflects official reports available at the time of writing.

[Source](https://www.anthropic.com/research/agents-in-biology)
