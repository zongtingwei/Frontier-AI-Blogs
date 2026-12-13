---
article_id: 27d7361c784072cf5983
source_content_hash: ef9f75746c2fade69ef877eb7b8dfc29e977f95493df4b4107ce13646a2ecc0e
source_summary_hash: 78f8757c33812f1d41f9dc381bf0bbd6844ef78cfc43e7d95293bfdb360e8d52
generated_at: '2026-12-13T12:42:26+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Clio is an automated analysis tool that enables privacy-preserving
  analysis of real-world language model use
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:17+00:00'
  input_hash: bcd076247f2b506cf12b97da83c7536a9a6a3d94481284f6f0438404a79825de
---

# Clio: A system for privacy-preserving insights into real-world AI use

The post introduces Anthropic's Clio (Claude insights and observations), an automated tool that analyzes real-world usage patterns on claude.ai while protecting privacy. It works through four Claude-driven steps: extracting conversation features, semantic clustering, generating cluster descriptions, and building a hierarchy. Analysis of 1 million conversations found web and mobile app development tasks exceed 10% of usage, teaching-related tasks over 7%, and business strategy and operations nearly 6%. Anthropic also reports using Clio to support Trust and Safety work, including discovering coordinated abuse account networks, identifying false positives and negatives, and monitoring emerging risks during high-stakes events such as the 2024 US election and before the computer use feature launch.

## Practical use

Shows how to do privacy-preserving automated clustering analysis at scale on conversation data (anonymization, aggregation, minimum frequency thresholds), and how a vendor uses such a tool to supplement safety monitoring and policy enforcement. Useful reference for designing similar user behavior analytics or content moderation systems.

## Evidence and limitations

Data comes only from claude.ai Free and Pro users, so usage may differ from other AI systems. Privacy protection rests on official testing, and the blog acknowledges possible uncovered privacy leakage risks; the system was still being rolled out and is explicitly not used for automated enforcement actions.

[Source](https://www.anthropic.com/research/clio)
