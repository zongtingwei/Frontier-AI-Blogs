---
article_id: c28c3560fea0bce3798f
source_content_hash: 3feee560f3f5f2021198c2656e0c8798e328d939df0c58632e3792ed03af7916
source_summary_hash: 8a75e6d57cbee8fdd340673135da47f6bf98fa19ef2d9304f189030dd798cf46
generated_at: '2026-11-13T15:27:18+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Clio reconstructed the ground-truth distribution of topics in a synthetic
  dataset with 94% accuracy
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:12+00:00'
  input_hash: b196183a0ac5cafd8c0a1fa2ff2a4c8a8a1df1864ab0aa220fad2eec7a76c495
---

# Clio: A Technical Report on Privacy-Preserving Analysis of Real-World AI Use

Anthropic's Clio (Claude insights and observations) uses AI assistants to analyze millions of conversations and produce aggregate usage insights without humans reading raw conversations: models extract facets such as topic, language, and turn count, all-mpnet-base-v2 embeddings and k-means form semantic clusters, and Claude 3.5 Sonnet names and describes clusters, recursively organizes them into hierarchies, and supports interactive map and tree views; four privacy layers remove private information during conversation summarization, enforce minimum independent-account and conversation counts, remove private information again during cluster summarization, and audit and remove privacy-containing clusters. On 19,476 multilingual synthetic conversations, Clio reconstructed the known topic distribution with 94% accuracy versus a 5% random baseline and exceeded 92% in every tested language; a privacy audit of 5,000 conversations found no private information with a score below 3 by the cluster-summary stage, the privacy auditor achieved 98% accuracy on a human test set, and analysis of one million Claude.ai Free and Pro conversations, excluding Team, Enterprise, and API customers, found web and mobile development accounted for over 10% of conversations and writing, research, and education each for 6–10%, with language differences such as higher shares of eldercare and aging discussions in Japanese and Chinese. Safety applications included detecting coordinated cross-account abuse such as automated accounts producing SEO spam that were subsequently banned, monitoring unknown risks during the Claude 3.5 Sonnet computer-use launch and the 2024 US election, and comparing cluster-level concern scores with safety-classifier flagging rates, with Pearson r=0.71, to identify false positives involving resume advice, security-related programming, and D&D conversations and false negatives such as an unrestricted fictional-roleplay cluster with only 31% flagged; a single run processing 100,000 conversations was estimated to cost $48.81.

## Practical use

The report details the design and evaluation of large-scale AI usage analysis, including layered privacy safeguards, end-to-end distribution reconstruction, multilingual validation, and clustering to detect coordinated abuse and calibrate safety-classifier false positives and false negatives. Its synthetic-dataset construction methods and cost breakdown offer practical references for teams building similar monitoring systems.

## Evidence and limitations

Findings come from October–November 2024 Claude.ai consumer traffic, excluding Team, Enterprise, API, and zero-retention customers, and are model-specific rather than necessarily transferable; Clio cannot capture user intent or real-world behavioral consequences, aggregation thresholds may hide important clusters, and it is poorly suited to detecting isolated rare abuse. The 94% accuracy figure comes from synthetic data and falls to 84% on concerning synthetic data, some metrics use model self-evaluation with concern scores treated as ground truth, and the report says outputs should guide further investigation, with Anthropic taking no automated enforcement action based on clusters alone.

[Source](https://arxiv.org/pdf/2412.13678)
