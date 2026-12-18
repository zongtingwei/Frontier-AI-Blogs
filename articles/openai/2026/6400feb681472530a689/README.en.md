# What FDE Means at OpenAI

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-22

The blog describes OpenAI's Forward Deployed Engineering (FDE) team, formed in early 2025 to bridge the 'deployment gap' between model capabilities and reliable enterprise adoption. Its working principle is 'look at results first, engineer success, then scale': FDE embeds with customer teams to solve specific problems, then converts bespoke solutions into reusable ones as models improve. Examples include an AI verification pipeline with a semiconductor customer (targeted test generation saving ~48% time, kernel optimization delivering 22% median performance gains, debugging compressed from weeks to hours), later rebuilt on Codex by removing ~90% of custom code so onboarding a second team went from two months to one day; a Tax AI pilot with Thrive Holdings processing 7,000 tax forms with ~50% throughput gains; and a telecom voice customer service project that raised a key eval from ~60% to over 90% over six months.

## Practical use

Offers a methodology for enterprise AI deployment: building evals from concrete customer problems, working with Research to close model capability gaps, and replacing custom code with general product capabilities as models improve — a useful reference for AI delivery and deployment strategy.

## Evidence and limitations

All efficiency and performance figures are self-reported results from OpenAI's collaborations with specific customers (chip verification, tax processing, voice support) and may not generalize to other industries. The voice eval improvements depend on successive model snapshots and are vendor-reported rather than independently evaluated, and the Tax AI throughput gains come from a pilot with no data yet on long-term or larger-scale performance.

[Source](https://openai.com/index/forward-deployed-engineering-means)
