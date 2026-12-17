# Introducing the OpenAI Safety Bug Bounty program

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-25

OpenAI announced a public Safety Bug Bounty program focused on identifying AI abuse and safety risks in its products, complementing its existing Security Bug Bounty. It covers three categories: agent-related risks (third-party prompt injection and data exfiltration requiring at least 50% reproducibility, agent products performing forbidden actions at scale on OpenAI sites, and MCP testing that must comply with third-party service terms), leakage of OpenAI proprietary information through model outputs and inference, and account/platform integrity issues such as bypassing anti-automation controls, manipulating account trust signals, or evading restrictions and bans. Submissions are triaged by the Safety and Security Bug Bounty teams and may be reassigned between the two programs; jailbreaks are out of scope, private bounty campaigns targeting specific harms (e.g., Biorisk content for ChatGPT Agent and GPT-5) run periodically, and generic content-policy bypasses without demonstrable safety or abuse impact are excluded.

## Practical use

Helps security researchers understand the program's accepted scope, concrete submittable scenarios (prompt injection, data exfiltration, account integrity bypasses), and clear exclusions, so they can judge which findings are worth submitting and to which program.

## Evidence and limitations

The program covers the AI-specific safety scenarios listed in the blog; out-of-scope findings are considered case by case only when they cause direct user harm with actionable fix steps. Jailbreaks and generic content-policy bypasses are explicitly excluded, and specific harm types such as Biorisk are handled via separate, application-based private campaigns.

[Source](https://openai.com/index/safety-bug-bounty)
