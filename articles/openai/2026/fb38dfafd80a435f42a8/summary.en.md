---
article_id: fb38dfafd80a435f42a8
source_content_hash: 860f96daaa4ebe86942901d8fa100f3843eb54fc41de1ce162e051c7b539e5a7
source_summary_hash: 86437dd719540fc13d82f869e53e07218e3c5ad5e85a7628c510176584dcb562
generated_at: '2026-12-17T05:41:22+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: focused on identifying AI abuse and safety risks across our products
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:42:36+00:00'
  input_hash: 50fc6711dfd799dbed5f2e88ae550430dd6e639750a2cff2b3c3542070d0c501
---

# Introducing the OpenAI Safety Bug Bounty program

OpenAI announced a public Safety Bug Bounty program focused on identifying AI abuse and safety risks in its products, complementing its existing Security Bug Bounty. It covers three categories: agent-related risks (third-party prompt injection and data exfiltration requiring at least 50% reproducibility, agent products performing forbidden actions at scale on OpenAI sites, and MCP testing that must comply with third-party service terms), leakage of OpenAI proprietary information through model outputs and inference, and account/platform integrity issues such as bypassing anti-automation controls, manipulating account trust signals, or evading restrictions and bans. Submissions are triaged by the Safety and Security Bug Bounty teams and may be reassigned between the two programs; jailbreaks are out of scope, private bounty campaigns targeting specific harms (e.g., Biorisk content for ChatGPT Agent and GPT-5) run periodically, and generic content-policy bypasses without demonstrable safety or abuse impact are excluded.

## Practical use

Helps security researchers understand the program's accepted scope, concrete submittable scenarios (prompt injection, data exfiltration, account integrity bypasses), and clear exclusions, so they can judge which findings are worth submitting and to which program.

## Evidence and limitations

The program covers the AI-specific safety scenarios listed in the blog; out-of-scope findings are considered case by case only when they cause direct user harm with actionable fix steps. Jailbreaks and generic content-policy bypasses are explicitly excluded, and specific harm types such as Biorisk are handled via separate, application-based private campaigns.

[Source](https://openai.com/index/safety-bug-bounty)
