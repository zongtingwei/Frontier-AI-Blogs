---
article_id: e86aae62215a24bc76a7
source_content_hash: 7480587ed577233a8ebdc81b2181500b8d7e371d8b7f5a9b237c987b4da6464f
source_summary_hash: f297e620683ee74987249f9b2d939d7823b28e2abe5e07cdb6f3876a090c16a3
generated_at: '2026-12-16T03:46:48+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: GPT‑6 Cyber achieved code execution in every trial under conditions
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:48:21+00:00'
  input_hash: d0a7ce0a342355effb6f1d3445363d121d4950585355ebfc05270a289eafae31
---

# Dynamic Weird Machine Programming: GPT-6 Cyber Adaptively Exploits an NGINX HTTP/2 Vulnerability at Runtime

OpenAI's blog describes a technique called "dynamic weird machine programming," where the model reads the target's live heap memory state during an exploit, reasons over NGINX source code, and dynamically chooses an exploitation path instead of relying on a pre-written script. On a high-load Rocky Linux test server, against the NGINX HTTP/2 vulnerability found by Ikotas Labs (CVE-2026-123007), a hardcoded exploit stopped in every test run, while GPT-6 Cyber's agentic exploitation achieved code execution in every trial under the same conditions, without knowing the OS in advance. The agent also detected AVX-512 support at runtime and achieved both information disclosure and remote code execution.

## Practical use

Helps security teams reassess exploitability: for high-risk vulnerability triage, they can incorporate AI-assisted exploit testing and record success rates, side effects, target coverage, and required human effort to adjust CVSS scores and remediation priorities. Operators should upgrade to F5's patched NGINX 1.31.9 or 1.30.7.

## Evidence and limitations

Results come from OpenAI's own test environment with a single vulnerability (the NGINX HTTP/2 heap bug), and the attack success rate is self-reported by the company; they do not demonstrate the same effectiveness on other vulnerabilities or real production environments. The blog claims the technique affects exploitability assessment but provides no systematic cross-vulnerability validation; CVE numbering and fix versions follow F5's official releases.

[Source](https://openai.com/index/dynamic-weird-machine-programming)
