---
article_id: 482b7139a29a7e0dc418
source_content_hash: bc3f69ec8190eb4880bfef2c2a6dbccedb9e81c483524f1ee44d89ae806bc441
source_summary_hash: b312f0fec58308bcba26a33735130a7602fc727252c7d94367d437b9b1413241
generated_at: '2026-11-16T06:36:23+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Sonnet 4.5 achieves a higher probability of success given one attempt
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T06:37:49+00:00'
  input_hash: 52052797e1b409e78376f546f9ec125327748a732eb339e5e7053c220176ae48
---

# Building AI for Cyber Defenders: Evaluating Claude Sonnet 4.5's Security Capabilities

Anthropic describes training Claude to find and patch code vulnerabilities and test simulated security infrastructure, bringing Claude Sonnet 4.5's cybersecurity performance to or above that of Opus 4.1, released two months earlier. Reported results include a 76.5% success rate within 10 attempts on Cybench, compared with 35.9% for Sonnet 3.7 six months earlier; on CyberGym, it set a new record of 28.9% under a $2-per-vulnerability budget, reproduced vulnerabilities in 66.7% of programs when allowed 30 attempts, and found new vulnerabilities in more than 33% of projects through repeated attempts. The post also discusses the DARPA AI Cyber Challenge and the Safeguards team's handling of misuse cases such as “vibe hacking,” and encourages defenders to begin experimenting with AI security applications promptly.

## Practical use

Concrete success rates and cost figures for Claude models on public benchmarks such as Cybench and CyberGym help assess their practical capabilities in vulnerability discovery and patching. A patch-generation experiment, in which 15% of patches were judged semantically equivalent to human reference patches, and feedback from HackerOne and CrowdStrike offer reference points for designing AI-assisted vulnerability remediation workflows.

## Evidence and limitations

The results come from Anthropic's own reporting and a small number of external benchmarks; Cybench and CyberGym use simulated settings or existing vulnerabilities rather than real-world attack-and-defense conditions, while Claude's own assessment of patch quality against reference patches is subject to false negatives. Partners' reported efficiency gains lack independent verification, and the post explicitly notes that many capabilities remained early-stage and below professional security practitioners' abilities, with no capability enhancements at the time specifically targeting advanced exploitation or malware development.

[Source](https://www.anthropic.com/research/building-ai-cyber-defenders)
