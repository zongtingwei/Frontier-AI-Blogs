# Dynamic Weird Machine Programming: AI Models Adapt Payloads at Exploit Runtime

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-15

OpenAI's 'Dynamic Weird Machine Programming' technique has models read a target's live state (such as heap memory contents) during exploitation and dynamically choose the next step, instead of relying on pre-written scripts. Testing the NGINX HTTP/2 heap overflow (CVE-2026-123007, found by Ikotas Labs) on a high-load Rocky Linux test server, a hardcoded exploit aborted every time, while an agentic exploit powered by GPT-6 Cyber achieved code execution every time under the same conditions, without prior knowledge of the OS, determining AVX-512 support at runtime and verifying both information disclosure and remote code execution impacts. The blog advises defenders to incorporate AI-assisted testing into vulnerability triage and raise CVSS priority when evidence supports it.

## Practical use

Helps security teams understand that model participation at runtime changes exploitability assessment: use the framework 'impact ≈ exploit reliability × exposed system count × importance', measure a vulnerability's reliability, side effects, exploitation cost, and applicable targets in a real test environment to prioritize remediation. Operators' direct action is upgrading to F5's released fixed versions, NGINX Open Source 1.31.9 or 1.30.7.

## Evidence and limitations

Results are based on OpenAI's self-reported testing of a single NGINX HTTP/2 vulnerability on Rocky Linux test servers, not covering other vulnerabilities, software, or real production environments; the success rates come from its own experimental conditions and do not generalize to all targets. The company says the associated defensive guidance, open-source skills, or testing tools are still under evaluation and planning and have not been released.

[Source](https://openai.com/index/dynamic-weird-machine-programming)
