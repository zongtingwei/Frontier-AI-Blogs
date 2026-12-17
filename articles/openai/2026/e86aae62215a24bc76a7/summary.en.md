---
article_id: e86aae62215a24bc76a7
source_content_hash: ef3bbfa2a9d0a5326858f4f18e2f08bedc7c47c5bc623e635a97db3b4f7a6ce4
source_summary_hash: cfce16569ffa4a3753e941b65c398a13ec145f05c8db6f48550d116b7da03e12
generated_at: '2026-12-17T05:40:54+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: GPT‑6 Cyber achieved code execution in every trial under conditions
  where a conventional exploit consistently failed
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:42:47+00:00'
  input_hash: edb2928120da8c16d43fcb99cba38c146de1e5f679e3f96a93f1081909483209
---

# Dynamic Weird Machine Programming: AI Models Adapt Payloads at Exploit Runtime

OpenAI's 'Dynamic Weird Machine Programming' technique has models read a target's live state (such as heap memory contents) during exploitation and dynamically choose the next step, instead of relying on pre-written scripts. Testing the NGINX HTTP/2 heap overflow (CVE-2026-123007, found by Ikotas Labs) on a high-load Rocky Linux test server, a hardcoded exploit aborted every time, while an agentic exploit powered by GPT-6 Cyber achieved code execution every time under the same conditions, without prior knowledge of the OS, determining AVX-512 support at runtime and verifying both information disclosure and remote code execution impacts. The blog advises defenders to incorporate AI-assisted testing into vulnerability triage and raise CVSS priority when evidence supports it.

## Practical use

Helps security teams understand that model participation at runtime changes exploitability assessment: use the framework 'impact ≈ exploit reliability × exposed system count × importance', measure a vulnerability's reliability, side effects, exploitation cost, and applicable targets in a real test environment to prioritize remediation. Operators' direct action is upgrading to F5's released fixed versions, NGINX Open Source 1.31.9 or 1.30.7.

## Evidence and limitations

Results are based on OpenAI's self-reported testing of a single NGINX HTTP/2 vulnerability on Rocky Linux test servers, not covering other vulnerabilities, software, or real production environments; the success rates come from its own experimental conditions and do not generalize to all targets. The company says the associated defensive guidance, open-source skills, or testing tools are still under evaluation and planning and have not been released.

[Source](https://openai.com/index/dynamic-weird-machine-programming)
