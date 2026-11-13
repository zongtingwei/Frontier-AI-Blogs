---
article_id: a6a8ae1d6a867177052c
source_content_hash: 435486f59ff0e5bce1c81912646516b7ebe183e1892e187c87bee279fb5d153a
source_summary_hash: a521da3eced1cde2da48a9e6982877bddd32341d847e3ce0d39f300821287056
generated_at: '2026-11-13T10:51:27+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: While the team hasn’t isolated metrics attributable to any single AI
  assistant, the signals are positive
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:02+00:00'
  input_hash: 999f81be9f6004f8f2e20da287cb2fa60fba20737b3d60c643cdd09186e6935a
---

# Stripe deploys Claude Code to 1,370 engineers with zero-configuration enterprise rollout

Working with Anthropic, Stripe developed signed enterprise binaries preinstalled via internal mechanisms with configured rules, credentials, and authentication, deploying Claude Code to 1,370 engineers alongside training that treats the model like onboarding a new engineer lacking business context—providing docs, examples, and architecture information. The case reports one team completed a 10,000-line Scala-to-Java migration in four days using Claude models, versus an estimated ten engineering-weeks of manual work.

## Practical use

Offers a concrete reference for enterprise coding-assistant rollouts, including signed software distribution, centralized configuration, tooling matched to developer work habits, and spreading effective context-organization practices within teams.

## Evidence and limitations

Stripe enabled six coding assistants simultaneously, so no single tool's efficiency contribution has been isolated; the migration case's manual-time figure is an estimate. Agents for fault detection and remediation remain exploratory, and the article does not show improved system reliability.

[Source](https://claude.com/customers/stripe)
