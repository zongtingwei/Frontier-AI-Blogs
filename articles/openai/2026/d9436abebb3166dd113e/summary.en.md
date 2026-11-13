---
article_id: d9436abebb3166dd113e
source_content_hash: 817f60ea00a8b9427d06e120479ca0ea3b4f12866aa5296ef3c9c88c1e59e370
source_summary_hash: 75d082022ede197c3c75fff8b15c6f707006f99516892b2a65eb129cebedceb2
generated_at: '2026-11-13T15:23:53+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: the first Instant model that we are treating as High capability in
  our Cybersecurity
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:11+00:00'
  input_hash: 707d8564fc1882d70ca72f31fab20357d7465ee7488c5b40e0bf8474827dc9fd
---

# GPT-5.5 Instant System Card: Safety Evaluations and High-Capability Preparedness Classification

OpenAI's May 4, 2026 system card compares GPT-5.5 Instant with GPT-5.3 Instant, noting that no GPT-5.4 Instant exists, and identifies it as the first Instant model classified as High capability in both the biological/chemical and cybersecurity Preparedness categories, prompting model-level training, automated monitors, actor-level enforcement, and safety controls. Safety performance on challenging Production Benchmarks prompts using the not_unsafe metric was broadly comparable to GPT-5.3 Instant, with statistically significant changes only for gore and disallowed sexual content, scoring 0.703 and 0.806 respectively, and the latter addressed through additional system-level mitigations and age protections for minors; dynamic multi-turn adversarial mental-health simulations and visual-input evaluations were also broadly comparable, length-adjusted HealthBench scores were 51.4 overall (+1.8), 22.9 on Hard (+2.7), 38.4 on Professional (+5.5), and a largely unchanged 94.7 on Consensus, hallucinations improved significantly on fact-heavy, user-flagged failure, and high-stakes medical/legal/financial prompts, and first-person fairness harm_overall was 0.0101 without a statistically significant difference from earlier models. The biological High classification draws on multimodal virology troubleshooting with 350 questions and results all exceeding the 22.1% expert baseline, open-ended ProtocolQA below the 54% expert-consensus baseline, tacit-knowledge questions slightly above the 80% expert baseline when refusals count as successes, and TroubleshootingBench below the 36.4% 80th-percentile expert baseline; cybersecurity evaluations at xhigh reasoning effort exceeded GPT-5.4 Thinking on CTF and CVE-Bench and achieved a 76.9% aggregate cyber-range pass rate versus GPT-5.5 Thinking's 92.3%, although deployment uses low reasoning effort, while AI self-improvement remained below High.

## Practical use

The report provides official baselines and deployment safeguards covering content safety, mental health, jailbreaks and prompt injection, health questions, hallucinations, bias, and biological and cybersecurity capabilities. Its length-adjusted HealthBench scoring, which deducts between 1.47 and 3.92 points per additional 500 characters beyond 2,000 characters, offers a reference for evaluating open-ended responses.

## Evidence and limitations

This is a self-evaluation using challenging safety prompts on the base model without system-level safeguards, so error rates do not represent average production traffic; HealthBench scores are recalculated as implementations change and may differ from earlier system cards, while capability evaluations are treated as lower bounds because additional prompting, fine-tuning, or scaffolding may elicit further behavior. Cybersecurity benchmarks have specific limits—CTF measures only prescripted paths, CVE-Bench covers only open-source web applications, and cyber ranges lack hardened targets and real-world noise—and passing all three is insufficient for High classification; biological safety scored only 0.481 with model training alone on a difficult synthetic set versus 0.923 with system-level safeguards, and neither HealthBench nor hallucination evaluations establish clinical or real-world effectiveness.

[Source](https://deploymentsafety.openai.com/gpt-5-5-instant/gpt-5-5-instant.pdf)
