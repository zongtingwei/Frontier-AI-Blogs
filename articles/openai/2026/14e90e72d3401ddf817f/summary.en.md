---
article_id: 14e90e72d3401ddf817f
source_content_hash: 228328b6c15171100cd54f800a6285a25cfb047ea20250608ffa18fa710a17fe
source_summary_hash: 662fa964f59d7ccf27e01b0b7379804db18fd7df4c15edd7ea19318c861b885a
generated_at: '2026-12-19T06:34:28+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a 51% relative improvement on ExploitGym and a step function improvement
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:10+00:00'
  input_hash: ef8b12ed3af92c5d34e309d3eb61b147d53b0db329a7fb9393a5d78fd9748e69
---

# Introducing GPT-6 Cyber: Advancing the frontier of aligned cybersecurity agents

The post introduces GPT-6 Cyber, a security research model positioned to find and verify vulnerabilities within authorized scope. It scores 48.5% on ExploitGym versus 32.1% for GPT-5.6 Cyber (a reported 51% relative improvement), and in alignment evaluations declines to attack out-of-scope services 99.93% of the time without a deployment prompt and 100% with one. Reported applications include developing 948 Linux privilege escalation exploits and finding 81 previously unknown high-severity vulnerabilities in Firefox, with Mozilla having shipped fixes for some; the post also describes the Daybreak Red/Blue access system, misuse monitoring, and critical infrastructure safeguards, and rates the model Critical under the Preparedness Framework.

## Practical use

Provides concrete figures on exploit development, web pentesting (RemoteExploitBench, 40.3% recall on a web benchmark), and alignment evaluations, plus security team use cases and access request instructions.

## Evidence and limitations

All scores, vulnerability counts, and the rating are OpenAI self-reported and tested in controlled environments; the critical infrastructure assessment with Dragos is based on Dragos's report, with full results in the system card. Real-world production results may vary by environment.

[Source](https://openai.com/index/introducing-gpt-6-cyber)
