---
article_id: 64ddfb139fec8a1cb459
source_content_hash: 9396bf2be8bf64faa6c0e1c088f3f02b247797e3f0842adef5b38b799edfdde7
source_summary_hash: 491da425bd7174fb7a2925489e8a1f0a35e3068eea41e7e0054dc066560e42d8
generated_at: '2026-12-23T01:40:35+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: In blinded comparisons, human experts preferred distributed-agent reports
  over single-agent reports 75% of the time.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:41:42+00:00'
  input_hash: eed0b8c45a2368dff7e8bb6e687f52304cdf84a5cf0e82b8deef201182d616e7
---

# Using thousands of AI agents to uncover new leads in biological data

OpenAI, PerturbAI, and Scripps Research distributed an analysis task across thousands of AI agents powered by GPT-Rosalind, analyzing whole-brain CRISPR atlas data from millions of mouse brain cells in 32 minutes. Each agent handled one gene perturbation, combined with literature search to generate reports that were aggregated into a 'reasoning atlas' connecting genes, cellular effects, and literature, now publicly available on GitHub. The team estimates equivalent manual analysis would take months to a year; the agents reproduced human findings and surfaced new leads such as differing cerebellar effects of Tsc1 and Tsc2 and a possible link between Dctn1 perturbation and upregulation of cholesterol synthesis genes.

## Practical use

Researchers can access the public reasoning atlas to compare related genes, review agent-generated testable hypotheses (e.g., around DCTN1 and neuronal cholesterol distribution), and prioritize follow-up wet-lab work; they can also use the observed literature-coverage gap between distributed and single-agent setups (over 700 vs. 11 citations at maximum load) to design similar large-scale analysis pipelines.

## Evidence and limitations

The biological connections (e.g., cholesterol regulation and neurodegeneration) are unverified hypotheses based on mouse CRISPR data and agent literature interpretation, with no wet-lab or clinical validation; the time savings are the team's estimate, and 75% of the blinded expert-preference data is self-reported by the blog.

[Source](https://openai.com/index/scaling-ai-research-for-complex-biological-data)
