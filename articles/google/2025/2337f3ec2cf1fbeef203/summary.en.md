---
article_id: 2337f3ec2cf1fbeef203
source_content_hash: a63f19d17d3b632d5019cfabdafb4f066a32cd1c6767d69289e5b26622844fa0
source_summary_hash: 5f70d9ee678a02b918affbaff869189de421bfa29605cb114e1df33eae670d38
generated_at: '2026-11-16T11:12:18+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: We fine-tuned Gemini on a large dataset of realistic scenarios, where
  ART generates effective indirect prompt injections
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:18+00:00'
  input_hash: b8aa7ab31c0cee360df7cc79ec8a172fccb9624979d01072958bb22f8d3ed067
---

# Gemini 2.5 Safeguards Against Indirect Prompt Injection

The blog introduces Lessons from Defending Gemini Against Indirect Prompt Injections, explaining how malicious instructions in retrieved content could induce agents to disclose data or misuse permissions. Automated red teaming showed that baseline defenses such as Spotlighting and Self-reflection became much less effective against adaptive attacks. The team then fine-tuned Gemini on realistic injection scenarios for model hardening. Google DeepMind reports a lower attack success rate without significantly affecting normal-task performance and recommends defense-in-depth with input/output checks and system guardrails.

## Practical use

It offers concrete guidance for agent security testing: static attacks are insufficient, evaluations should include attacks that adapt to defenses, and model hardening should be combined with layered system protections.

## Evidence and limitations

The findings come from Google DeepMind's own testing, and the blog provides no numerical attack-success or performance results. Model hardening does not confer complete immunity, so new vulnerabilities still require continuous adaptive evaluation.

[Source](https://deepmind.google/blog/advancing-geminis-security-safeguards)
