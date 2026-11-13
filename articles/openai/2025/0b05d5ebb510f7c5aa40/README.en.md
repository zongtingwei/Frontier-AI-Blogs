# Consensus uses GPT-5 and the Responses API to turn weeks of research into minutes

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-10-23

Consensus built a Scholar Agent using GPT-5 and the Responses API, splitting literature research into four agent roles: planning, retrieval, reading, and synthesis. The system organizes papers, metadata, and key findings into a traceable evidence package before generation, and declines to answer when no research meets its quality threshold. The team reports that in early evaluations GPT-5's tool calling and planning were more stable, and the product has been extended to clinical evidence retrieval.

## Practical use

Offers an architecture reference for literature research assistants, especially role decomposition, pre-generation evidence assembly, citation traceability, refusal conditions, and cross-agent evaluation.

## Evidence and limitations

The speed, reliability, and model comparison claims come from a vendor case study, and the text does not provide full evaluation design. The medical retrieval feature does not constitute clinical efficacy validation, and agents for tasks like experiment reproduction remain future directions.

[Source](https://openai.com/index/consensus)
