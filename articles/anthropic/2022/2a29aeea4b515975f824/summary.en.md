---
article_id: 2a29aeea4b515975f824
source_content_hash: 7aef806929dadd7225b4f92ffeccc4785d511350aaff3ebdf74445f85a6d3168
source_summary_hash: b95ff40e118766716132a3e4f48ae3543fa1a5ebcab809815d1073be6fbe8919
generated_at: '2026-11-13T15:28:16+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Models trained with reinforcement learning from human feedback become
  increasingly difficult to red team
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:13+00:00'
  input_hash: 1ace2ab1fb24f23784335f722b4e90ff15273f2b1ac8eb0d6e023d07b5047502
---

# Anthropic Report: Red Teaming Language Models to Reduce Harms

Anthropic’s 2022 study asked participants to elicit offensive or harmful outputs from models with 2.7B, 13B, and 52B parameters under different safety interventions, collecting about 40,000 attacks released in the hh-rlhf repository. Attacks were clustered into topics such as misinformation, violence, and discriminatory requests, with red-teamers rating misinformation attacks as more successful than digital-piracy attacks; comparisons of Plain LM, Prompted LM, rejection sampling, and RLHF found that the two techniques using red-team data produced fewer harmful outputs. Larger RLHF models became increasingly difficult to attack successfully, while other safety techniques showed little change with scale, and the report called for common red-teaming standards in a community lacking shared norms.

## Practical use

The report describes the design of red-teaming procedures in 2022, methods for categorizing attack topics, and comparative evidence on rejection sampling and RLHF for reducing harmful outputs. Its public dataset of about 40,000 attacks can be reused in safety evaluation research.

## Evidence and limitations

Results depend on Anthropic’s models, attacker population, and harm-scoring methods at the time, with attack success rated by the red-teamers themselves. The findings reflect the 2022 study and may not generalize to later models or other deployment settings.

[Source](https://assets.claude.com/82564d4ec2451b2eed2e0796b7c658fc989f0c1a.pdf)
