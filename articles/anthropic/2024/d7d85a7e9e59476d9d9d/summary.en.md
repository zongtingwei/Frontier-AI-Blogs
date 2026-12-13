---
article_id: d7d85a7e9e59476d9d9d
source_content_hash: 9e1356927fa67389c6f863b63d967cc17324257cf2b8970512dcbe4ef93e215a
source_summary_hash: 8240e44cf06a11a1a013ead93a2d16fa5a580431cf3eeb3c9bc50e3e4dfe1108
generated_at: '2026-12-13T12:42:27+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: election-related activity constituted less than 0.5% of overall use
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:09+00:00'
  input_hash: 7302738eeec5dab16a881e053c961ad8e67b25715c8fff06e380a3f5c13e7a88
---

# Anthropic's report: AI safety measures and Clio analysis during the 2024 elections

The blog describes three safety measures Anthropic took during the 2024 election cycle, Claude's first major election year: a usage policy banning campaign work and election interference, more than ten rounds of red-teaming with external policy experts, and directing voting queries to nonpartisan authoritative sources like TurboVote. There were about 100 election-related enforcement actions globally; election-related activity was under 0.5% of total use, rising to just over 1% before the US election, with roughly two-thirds of conversations asking Claude to analyze and explain political systems, policies, and current events. The blog also covers using the Clio tool to cluster raw conversations to identify usage patterns, and a case of adding a knowledge-cutoff prompt to the model after France's snap elections.

## Practical use

Readers can learn the actual scale of misuse during elections, how policy testing and enforcement were conducted, and how automated usage-analysis tools like Clio support safety monitoring; the transparent handling of knowledge cutoffs is a useful reference for designing model limitation prompts.

## Evidence and limitations

The data comes from Anthropic's self-reported product usage analysis and enforcement statistics, reflecting only its own platform and not AI's overall impact on elections. As the platform's own summary, the misuse scale and effectiveness of the measures are not independently verified, and statements reflect conditions at the time.

[Source](https://www.anthropic.com/news/elections-ai-2024)
