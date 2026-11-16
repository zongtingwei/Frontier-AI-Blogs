---
article_id: 0b1dcee4cb5d7740eb81
source_content_hash: 0a58d83ecb760956f0a642d7a49d4014602c94205710a9f6ca7d1e2fe11e6ec1
source_summary_hash: 8200fb772c3d8d69a1557ab435a3baa503579bb88c1baa74729e848241cbb2da
generated_at: '2026-11-16T06:38:42+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: However, it lagged behind the best human teams at the toughest challenges.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T06:38:45+00:00'
  input_hash: 0d11882225276cba4a5859973a8db8806b3b61f6a62947b1cc902908479a5b95
---

# Claude is competitive with humans in (some) cyber competitions

Anthropic reports results from having Claude compete in seven cybersecurity competitions in 2025: it solved 32 of 41 challenges in PicoCTF, ranking in the global top 3%, but solved no challenges in PlaidCTF or the DEF CON CTF qualifiers. Running in parallel, providing tools to autonomously read files and submit answers, and access to Kali Linux helped complete simpler tasks quickly. Sustained defense exposed context and memory problems, such as terminal animations filling the context window and task drift after recursive summarization.

## Practical use

Offers a reference for designing agentic security evaluations spanning tool configuration, parallel execution, solve speed, and long-term task stability; also helps identify simple tasks suitable for automated penetration testing assistance and where humans should take over.

## Evidence and limitations

Results come from official competition practice and do not represent full capability in real cyber environments. Some defensive conditions were unequal: Claude faced fewer attacks in preliminary rounds, regional finals excluded physical devices defended by human teams, and tool configuration affected performance; implications for attack-defense balance are author inference, not causal verification of actual attack or defense effectiveness.

[Source](https://www.anthropic.com/research/cyber-competitions)
