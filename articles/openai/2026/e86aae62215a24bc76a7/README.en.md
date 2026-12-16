# Dynamic Weird Machine Programming: GPT-6 Cyber Adaptively Exploits an NGINX HTTP/2 Vulnerability at Runtime

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-15

OpenAI's blog describes a technique called "dynamic weird machine programming," where the model reads the target's live heap memory state during an exploit, reasons over NGINX source code, and dynamically chooses an exploitation path instead of relying on a pre-written script. On a high-load Rocky Linux test server, against the NGINX HTTP/2 vulnerability found by Ikotas Labs (CVE-2026-123007), a hardcoded exploit stopped in every test run, while GPT-6 Cyber's agentic exploitation achieved code execution in every trial under the same conditions, without knowing the OS in advance. The agent also detected AVX-512 support at runtime and achieved both information disclosure and remote code execution.

## Practical use

Helps security teams reassess exploitability: for high-risk vulnerability triage, they can incorporate AI-assisted exploit testing and record success rates, side effects, target coverage, and required human effort to adjust CVSS scores and remediation priorities. Operators should upgrade to F5's patched NGINX 1.31.9 or 1.30.7.

## Evidence and limitations

Results come from OpenAI's own test environment with a single vulnerability (the NGINX HTTP/2 heap bug), and the attack success rate is self-reported by the company; they do not demonstrate the same effectiveness on other vulnerabilities or real production environments. The blog claims the technique affects exploitability assessment but provides no systematic cross-vulnerability validation; CVE numbering and fix versions follow F5's official releases.

[Source](https://openai.com/index/dynamic-weird-machine-programming)
