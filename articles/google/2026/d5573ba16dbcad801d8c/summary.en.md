---
article_id: d5573ba16dbcad801d8c
source_content_hash: 023c537bb109f6c842ee93844c9b79b6f5a5a41b3629151826cb114b0cc8ce40
source_summary_hash: 679870d76cc757b1dc88fcdcd63e94bfee109fe9a8d5623f641c21af7d6333fa
generated_at: '2026-11-18T03:09:53+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Each of these layers is implemented assuming another layer could miss
  an edge case
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-18T03:09:53+00:00'
  input_hash: e61adb5c8e585ed2f7c316cf830c75e75112d26150c83890dc291c3c2df97151
---

# Gemini's Five-Layer Defense-in-Depth Architecture for Agents

Using an investigation into an unexpected $389 electricity bill, the blog explains five layers of Gemini agent protection: hardware-isolated microVMs, prompt-injection defenses covering incoming content, model behavior and outbound links, Policy Guardian checks on commands and files, real-time Action Safety Agent review of consequential actions, and user takeover for sensitive steps such as sign-in. Google says pre-launch red teams planted hidden injections in documents, emails and web pages to test data leakage, confirmation bypasses and sandbox abuse, then converted findings into continuously running automated tests.

## Practical use

The article maps concrete controls to agent execution isolation, untrusted-content handling, code execution, external actions and human handoff, and provides realistic scenarios for red-team exercises and continuous regression testing.

## Evidence and limitations

This is Google's description of its architecture and intended behavior, not independent security certification. It explicitly acknowledges that no detector catches every injection attempt, requiring deterministic outbound-link rules, confirmations and layered fallback controls. Red-team testing and ongoing reviews do not establish that all new capabilities or edge-case attacks are blocked.

[Source](https://blog.google/security/how-geminis-defense-in-depth-approach-works)
