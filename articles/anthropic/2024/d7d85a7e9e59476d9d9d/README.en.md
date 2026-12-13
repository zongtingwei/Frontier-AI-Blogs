# Anthropic's report: AI safety measures and Clio analysis during the 2024 elections

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-12-12

The blog describes three safety measures Anthropic took during the 2024 election cycle, Claude's first major election year: a usage policy banning campaign work and election interference, more than ten rounds of red-teaming with external policy experts, and directing voting queries to nonpartisan authoritative sources like TurboVote. There were about 100 election-related enforcement actions globally; election-related activity was under 0.5% of total use, rising to just over 1% before the US election, with roughly two-thirds of conversations asking Claude to analyze and explain political systems, policies, and current events. The blog also covers using the Clio tool to cluster raw conversations to identify usage patterns, and a case of adding a knowledge-cutoff prompt to the model after France's snap elections.

## Practical use

Readers can learn the actual scale of misuse during elections, how policy testing and enforcement were conducted, and how automated usage-analysis tools like Clio support safety monitoring; the transparent handling of knowledge cutoffs is a useful reference for designing model limitation prompts.

## Evidence and limitations

The data comes from Anthropic's self-reported product usage analysis and enforcement statistics, reflecting only its own platform and not AI's overall impact on elections. As the platform's own summary, the misuse scale and effectiveness of the measures are not independently verified, and statements reflect conditions at the time.

[Source](https://www.anthropic.com/news/elections-ai-2024)
