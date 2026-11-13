---
article_id: 2ef1fbc3458e029d755f
source_content_hash: 190972dfa3a80cc8b30257f66e57f5d556dd6f4059224c1d440d8625e488fe56
source_summary_hash: 30060839f0e1db5fd09f73810aa63ba5442cbcd52adf6a3a10003f7542440b80
generated_at: '2026-11-13T10:52:14+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: These attack chains demonstrate the model’s ability to create sophisticated,
  multi-step exploits
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:20+00:00'
  input_hash: 6439c41d0c1721efb2f59eb8b6fd6971b822cc63c1ecea2e5c42d1ccb1c266aa
---

# Discovering and exploiting vulnerabilities in critical, real-world software with Claude

Anthropic reports using an unreleased internal research model to build five categories of attack chains involving Chrome, Safari, Android, Windows, and Linux after an initial prompt, demonstrating impacts including code execution, data access, lock-screen bypass, and denial of service. The company says the relevant issues were coordinated with vendors and fixed, and it shares lessons on large-scale parallel scanning, strategy diversity, and unified verification, recommending moving security scanning earlier into the code-change stage.

## Practical use

Gives defense teams a case study for assessing model-assisted vulnerability research and a reference for scan coverage, finding verification, and integrating security checks into development workflows.

## Evidence and limitations

The results come from selectively disclosed vendor cases and proof-of-concept demonstrations, without overall success rates, compute costs, or independent reproduction statistics; they do not establish that publicly available Claude models have the same capabilities.

[Source](https://www.anthropic.com/research/discovering-vulnerabilities-with-claude)
