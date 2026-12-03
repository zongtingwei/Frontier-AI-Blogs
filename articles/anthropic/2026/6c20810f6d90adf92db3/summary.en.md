---
article_id: 6c20810f6d90adf92db3
source_content_hash: eedf63fbab2fa13f1f20a619f9300c568298a1abdfc91e77bfe450d2d4b528b0
source_summary_hash: 1ae0cbb520efae3a7b5a107cfcd4f13488db1ad741a8af757fab9136620eb37f
generated_at: '2026-12-03T01:54:46+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Opus 4.6 outperforms the industry’s next-best model (OpenAI’s GPT-5.2)
  by around 144 Elo points
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T01:55:43+00:00'
  input_hash: 806dd272ddad9ec56b79e2ca31ec8db76a7a65b3ee2c90c20e38bf639b611129
---

# Introducing Claude Opus 4.6

Anthropic introduces Claude Opus 4.6, highlighting improvements in coding, agent task persistence, and reliability on larger codebases, plus the first 1M-token context window (beta) for an Opus-class model. The company reports leading scores on Terminal-Bench 2.0, Humanity's Last Exam, GDPval-AA, and BrowseComp, including a roughly 144 Elo advantage over GPT-5.2 on GDPval-AA. The release also covers adaptive thinking, effort levels, context compaction, agent teams, Claude in Excel, and a PowerPoint research preview.

## Practical use

Developers can see the model's reported benchmark numbers, new API parameters (effort, adaptive thinking, context compaction, 128k output), and intended use cases to decide whether to upgrade and how to manage cost and latency.

## Evidence and limitations

The results are vendor-reported benchmarks from officially selected evaluations, and long-term stability and real-world workflow performance are not independently verified. The 1M context and some features are beta or research previews, and prompts over 200k tokens are billed at higher rates.

[Source](https://www.anthropic.com/news/claude-opus-4-6)
