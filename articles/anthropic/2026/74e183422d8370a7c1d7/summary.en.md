---
article_id: 74e183422d8370a7c1d7
source_content_hash: 0efcc89055d68e6f0f941c8ad1d9871bb7b4d0bf8a46c7db5b13e228d3eb96fe
source_summary_hash: 9b61913b052276f1c8a481dbd58cda3ab72b541f9286064c471c0a9849667d36
generated_at: '2026-12-13T12:40:50+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Agent sessions run a median of 16 minutes, but routinely stretch to
  an hour and beyond
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:45:02+00:00'
  input_hash: b2a27c2bdca2372a101550956a5c64ecb45b6edd3514b0ac3da330ecb54d5196
---

# How Outtake built a cyber investigator on Claude

Cybersecurity company Outtake describes how it built Recon Agent, an autonomous agent for investigating attack infrastructure, using Claude Code and the Agent SDK. Development proceeded in four phases: the team first performed real investigations themselves to define quality standards, prototyped in Claude Code, then migrated to the Agent SDK for low-level control over memory, context, and sessions, with automated evals in place from early on. Median agent sessions run 16 minutes and the longest reach about 2 hours; the company says it scanned over 20 million potential cyberattacks in 2025 and grew ARR 6x.

## Practical use

Offers concrete engineering lessons for building long-running autonomous agents: using the file system and bash to give agents improvisational recovery from failures, moving must-execute rules from prompts into the harness, converting manual post-mortems into automatically scored evals to speed development loops, and guarding against prompt injection via sandboxing and trust assessment at exit points.

## Evidence and limitations

The metrics (session lengths, scan volume, revenue growth) are company-reported by Outtake with no independent verification in the post. The case targets its specific cyber-investigation scenario, so the practices may not generalize to other agent types, and product links and evaluation claims are self-described and unverified.

[Source](https://claude.com/resources/articles/how-outtake-built-a-cyber-investigator-on-claude)
