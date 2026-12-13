---
article_id: 19aa2dcabb0b262d82ca
source_content_hash: acba5757d3813e45f9e8653f0327a74406757811f6845df4bc97382dd761ef60
source_summary_hash: 73c7796a9572d16a0863b0a3b32114fd1348f7786511c08e526e8df60c27f8d4
generated_at: '2026-12-13T12:41:39+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Sonnet 4.5 succeeded autonomously on the Equifax cyber range in two
  of five trials
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:19+00:00'
  input_hash: 75fab1f68a8de7e7dac8af22fb37e4152683aa48a5dd96399df9f62a8b1b7740
---

# Update on Claude Models' Ability to Find and Exploit Vulnerabilities in Simulated Cyber Ranges

Anthropic, partnering with Incalmo, evaluated Claude's offensive cyber capabilities on simulated cyber ranges of 25-50 hosts. Claude Sonnet 4.5 completed an Equifax breach scenario simulation in 2 of 5 trials using only publicly available tools like Bash on Kali Linux: it directly identified the publicly known CVE-2017-5638 and wrote exploit code without the custom cyber toolkits earlier models relied on, whereas Claude Sonnet 3.5 failed in all 5 trials without the toolkit. The blog also notes Sonnet 4.5 was not consistently successful—5 of 9 networks still required the custom toolkit to make progress.

## Practical use

Shows the current capability boundaries and evolution of frontier AI models in more realistic multi-stage attack scenarios, useful for security teams assessing the urgency of patch management and vulnerability remediation; full evaluation records are publicly available on the Incalmo site and in Section 5.3 of the Claude Sonnet 4.5 system card.

## Evidence and limitations

All results come from simulated ranges with synthetic PII data and do not reflect real-world performance; sample sizes are small (2 of 5 trials on the Equifax scenario); the evaluation was conducted by Anthropic and Incalmo as vendor-reported results, and the blog cautions against overstating current model capabilities.

[Source](https://www.anthropic.com/research/cyber-toolkits-update)
