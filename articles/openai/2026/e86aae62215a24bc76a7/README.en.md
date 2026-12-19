# Dynamic Weird Machine Programming

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-15

The blog describes 'dynamic weird machine programming', an exploitation technique where the model reads heap memory leaked from the target at runtime, consults NGINX source code to infer running state, and dynamically chooses next steps instead of relying on pre-written exploit scripts. Testing the NGINX HTTP/2 vulnerability (CVE-2026-123007) reported by Ikotas Labs, a hardcoded exploit always aborted on a high-load Rocky Linux server, while an agentic exploit using GPT-6 Cyber achieved code execution every time under the same conditions, including runtime detection of AVX-512 support. OpenAI recommends defenders incorporate AI-assisted testing into vulnerability triage and revise CVSS scores accordingly.

## Practical use

Helps security teams reassess real-world exploitability using the framework impact ≈ exploit reliability × number of exposed systems × system importance, useful for prioritizing remediation; the post lists concrete defenses: upgrade to NGINX 1.31.9 or 1.30.7, test interim mitigations with Shirudo, and rewrite legacy code in memory-safe languages.

## Evidence and limitations

Results come from OpenAI's own Rocky Linux test environment against a single NGINX HTTP/2 vulnerability, guided by experienced researchers, with no validation across other vulnerabilities, applications, or environments. GPT-6 Cyber and related products (Aardvark, Codex Security, Daybreak, Shirudo) are subject to future official availability, and the promised exploitability-assessment and testing tools had not been released as of publication.

[Source](https://openai.com/index/dynamic-weird-machine-programming)
