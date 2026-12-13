# Paving the way for agents in biology

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-08

The blog describes using the VirBench benchmark (120 virus sequence queries, 40 pathogens, human-verified true counts) to test how reliably agents such as Claude, Biomni OSS, Edison Analysis, and GPT retrieve sequences from NCBI Virus. Mean accuracy ranged from 16.9% to 91.3%, with high run-to-run variance within the same model, affecting downstream conclusions such as phylogenetic tree TMRCA estimates and therapeutic antibody epitope analysis. Working with NCBI researchers, the team built a deterministic retrieval tool, gget virus, after which all agents exceeded 90% accuracy (peaking at 99.7%) and run-to-run variability was largely eliminated; the authors argue biological databases should design infrastructure treating agents as users at scale.

## Practical use

Helps readers understand the specific failure modes of AI agents in biological data retrieval (missed results, filtering errors, metadata ambiguity, mid-run truncation on large result sets) and the approach of replacing model self-navigation with deterministic tool layers in scientific workflows, with direct relevance to building research agent pipelines and database interface design.

## Evidence and limitations

The conclusions rest on the VirBench evaluation of 120 queries and example analyses such as Ebolavirus, not wet-lab or clinical validation. The blog notes that gains from tools like gget virus may approach zero as models improve, so their long-term necessity is author speculation; the 2026 outbreak data cited reflects official reports available at the time of writing.

[Source](https://www.anthropic.com/research/agents-in-biology)
