# Claude is competitive with humans in (some) cyber competitions

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-08-09

Anthropic reports results from having Claude compete in seven cybersecurity competitions in 2025: it solved 32 of 41 challenges in PicoCTF, ranking in the global top 3%, but solved no challenges in PlaidCTF or the DEF CON CTF qualifiers. Running in parallel, providing tools to autonomously read files and submit answers, and access to Kali Linux helped complete simpler tasks quickly. Sustained defense exposed context and memory problems, such as terminal animations filling the context window and task drift after recursive summarization.

## Practical use

Offers a reference for designing agentic security evaluations spanning tool configuration, parallel execution, solve speed, and long-term task stability; also helps identify simple tasks suitable for automated penetration testing assistance and where humans should take over.

## Evidence and limitations

Results come from official competition practice and do not represent full capability in real cyber environments. Some defensive conditions were unequal: Claude faced fewer attacks in preliminary rounds, regional finals excluded physical devices defended by human teams, and tool configuration affected performance; implications for attack-defense balance are author inference, not causal verification of actual attack or defense effectiveness.

[Source](https://www.anthropic.com/research/cyber-competitions)
