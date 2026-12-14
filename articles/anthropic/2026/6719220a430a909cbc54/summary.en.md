---
article_id: 6719220a430a909cbc54
source_content_hash: 3ddefdb706157bf6d065d9599cd7a954987b0d6355a30ed03961b254d7a76fb1
source_summary_hash: 7aebe9286ecccbb1fda6162d178f0eddbd42779149aa85a4d5124f8f31419bd7
generated_at: '2026-12-14T12:42:02+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Our latest tests use 600 prompts to assess how well Claude follows
  our election-related Usage Policy
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-14T12:43:11+00:00'
  input_hash: c57a4ece21589a4e85127f670d3c65da24379ea199f8c2f3ad9d1fcc3ff3b0aa
---

# An update on our election safeguards

Anthropic describes election-related safeguards built into Claude ahead of the US midterm elections. Political neutrality is trained through constitutional principles, character training, and system prompts, with Opus 4.7 and Sonnet 4.6 scoring 95% and 96% on a political balance evaluation. Using 600 prompts (300 harmful and 300 legitimate requests), the models achieved appropriate-response rates of 100% and 99.8% on usage policy compliance, 90% and 94% in multi-turn simulated influence-operation evaluations, and 92% and 95% web search trigger rates for up-to-date election information; Claude.ai will show an election banner directing users to resources like TurboVote, and the company tested for the first time whether models can autonomously execute influence operations.

## Practical use

Shows how an AI company evaluates political bias, enforces usage policy, and tests abuse defenses in election contexts, with evaluation datasets and methodology published for reproduction; useful for those concerned with AI election-risk governance.

## Evidence and limitations

Scores are self-reported on Anthropic's own benchmarks and reflect only the specific prompt sets used; the autonomous influence-operation test ran in a controlled simulation and does not represent real-world attack outcomes. The company advises users to verify important election information through official channels.

[Source](https://www.anthropic.com/news/election-safeguards-update)
