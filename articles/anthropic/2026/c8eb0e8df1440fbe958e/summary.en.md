---
article_id: c8eb0e8df1440fbe958e
source_content_hash: 35e838d7c9430df09da3a434e6ff49695bbf3b798ed85a26ee93b3e15ab5ce33
source_summary_hash: 6344e149734f2b324060e40353e4a573160c65e09238b51bbd41d19a6feaecd9
generated_at: '2026-11-13T10:46:54+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The testers caught the dangerous command just 13.6% of the time
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:03+00:00'
  input_hash: d09dc23bb9b540033b5cc6efbdefdeedd845cf5ff8649344d019a14dc50eed5a
---

# Auto mode is now the default in Claude Code for Pro, Max, Ultra, and Team plans

Claude Code is making auto mode the default for listed subscription plans, using a classifier to review tool calls and block high-risk operations, reducing per-action manual confirmations, with no classifier surcharge on those plans. In a controlled study with 1,053 paid testers, automated review caught 89% of dangerous commands versus 13.6% for human review; red-teaming, prompt-injection testing, and production session analyses are also reported. Repeated blocks fall back to human approval, and admin configuration and manual review options remain.

## Practical use

Offers concrete dimensions for evaluating agent permission modes: dangerous-operation interception, prompt-injection defense, permission fatigue, and sustained work capability, plus the role of data boundaries and hard deny rules.

## Evidence and limitations

Controlled testing does not equal real incident rates; production analysis covers only flagged sessions from permitted usage, and PR-level increments cannot establish causation. Cross-product testing was constrained by versions and browser integration, zero successful attacks does not mean zero risk, and rollout notes include later updates.

[Source](https://claude.com/resources/articles/auto-mode-default-in-claude-code)
