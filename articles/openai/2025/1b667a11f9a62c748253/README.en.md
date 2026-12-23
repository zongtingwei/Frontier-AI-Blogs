# Estimating worst case frontier risks of open weight LLMs

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-08-05

OpenAI's paper introduces malicious fine-tuning (MFT), attempting to elicit maximum capabilities from the open-weight gpt-oss model in two domains: biological risk (RL environments with web browsing trained on threat-creation-related tasks) and cybersecurity (agentic coding environments trained on CTF challenges), then comparing frontier risk evaluations against open and closed models. Results show MFT gpt-oss is weaker than OpenAI o3, which itself falls below the Preparedness High capability level in both bio and cyber; compared with open-source models, gpt-oss may marginally improve biological capabilities but does not meaningfully advance the frontier.

## Practical use

Shows how the MFT evaluation framework is built (RL environments, CTF training), serving as a reference approach for assessing potential harms of future open-weight models; the findings supported OpenAI's decision to release the model at the time.

## Evidence and limitations

Results depend on the paper's evaluation setup and the model versions at the time. The "may marginally improve bio capabilities" claim is the authors' wording, and conclusions cover only bio and cyber domains, not other risk types.

[Source](https://openai.com/index/estimating-worst-case-frontier-risks-of-open-weight-llms)
