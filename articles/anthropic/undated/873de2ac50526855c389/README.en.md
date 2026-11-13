# August 2025 Threat Intelligence Report: AI-Assisted Cyberattacks and Fraud

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/475df974f7182d2d710f4287357dc52c1cc4675a05b9159fcd87ab7873c8fa73.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report compiles Claude abuse cases identified by Anthropic through threat investigations, platform activity analysis, public sources, and partner intelligence: the GTG-2002 data-extortion operation used Claude Code to assist intrusions, analyze stolen material, and generate extortion content, potentially affecting at least 17 organizations in the preceding month according to the report and showing model involvement in actual operations and decisions. Other cases include North Korean remote-employment fraud, AI-assisted ransomware services priced at $400–$1,200, and an operation attributed to Chinese actors that lasted nine months and covered 12 of the 14 MITRE ATT&CK tactic categories; fraud cases also involved using Model Context Protocol (MCP) to analyze stealer logs and profile victims, credit-card crime platforms, and romance-scam bots. Anthropic reported banning linked accounts, developing dedicated classifiers, strengthening malware detection, and sharing technical indicators, including a case in which two of four accounts created by a North Korea-linked operation were automatically banned and the other two were later abandoned without submitting prompts, although these investigations and interventions do not directly quantify AI's incremental impact across the criminal ecosystem.

## Practical use

The cases help enterprise security teams identify AI involvement at different stages of attacks and fraud, supporting account-abuse monitoring, threat-intelligence correlation, and detection-rule design. They also help distinguish risks from models providing advice and agents actually executing operations.

## Evidence and limitations

Evidence mainly comes from vendor investigations, with some identity attributions, deployment assessments, and impact claims based on judgment or external reporting; examples are often simulated or sanitized, and ransom demands do not establish actual revenue. The automatic-ban case contains no actual prompt records, making intended use speculative, while the synthetic-identity-services section repeats details from the credit-card crime case and therefore does not establish an independent technical implementation.

[Source](https://www-cdn.anthropic.com/b2a76c6f6992465c09a6f2fce282f6c0cea8c200.pdf)
