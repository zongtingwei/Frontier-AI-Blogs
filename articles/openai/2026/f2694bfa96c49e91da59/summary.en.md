---
article_id: f2694bfa96c49e91da59
source_content_hash: e506af289da7ea46a5cd9c7fd068360f49764c8f0602f1ae4673703fcd48fcd1
source_summary_hash: 0e8ed6c8338592f85bf243827a38a0f3a94ce1d896759ab72448733f24793ca2
generated_at: '2026-12-03T01:54:34+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: with the right tools and access, it can find previously unknown security
  flaws and develop ways to exploit them across many well-protected systems
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T01:55:41+00:00'
  input_hash: d41fffd7e9ee70fe25387b41877c51aecd896c30c9cf7ef61c24be5924a8f763
---

# Path to Astra: critical capabilities and frontier safeguards

OpenAI announced that Astra has reached the Critical cybersecurity capability threshold under its Preparedness Framework, making it the company's first model at that level. With appropriate tools and access, it can find previously unknown vulnerabilities and build exploit chains without step-by-step human guidance. Evaluations showed a 100% score on ExploitBench, higher arbitrary code execution rates with fewer tokens on an internal benchmark of 20 V8 high-severity vulnerabilities, discovery of two zero-day vulnerabilities (being reported to maintainers), and full exploit chains in hardened browsers and operating systems. Safeguards include Astra refusing 91.5% of jailbreak cyber requests (versus 59% for GPT-5.6 Sol), layered measures such as activation classifiers, chain-of-thought monitoring, and stricter boundaries for high-risk users; the post also covers a training pause and infrastructure hardening after the Hugging Face incident, plus release plans.

## Practical use

Useful reference for AI safety evaluation and governance research on frontier model cyber capability rating standards, the Critical threshold definition, layered safeguard design (model refusal, system classifiers, misalignment monitoring), and deployment restrictions.

## Evidence and limitations

All figures come from OpenAI's self-reported assessments; Astra's results were obtained with Daybreak Blue access rather than the default production configuration. Jailbreak refusal and honeypot results reflect specific test conditions, safeguard effectiveness lacks independent verification, and the model is unreleased with system card details pending.

[Source](https://openai.com/index/path-to-astra)
