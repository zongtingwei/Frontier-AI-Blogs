---
article_id: 0c0b4fb70cfc16f629bc
source_content_hash: 870857e8510c92d1aa58422fcc32bcdcbadda26e7575c08eeb7611899ce87ff2
source_summary_hash: 1ad0e46661aa042d4f5734a9e424386184275f316fa0427f4c144bcb6b07017b
generated_at: '2026-12-13T12:40:12+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: It can read your inbox, draft replies, book things, and run routines
  while you are away.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:51+00:00'
  input_hash: dda854fbed9f5bbbc6ab2d8a8e1efd000bb47e1fb60d18eb2c3fb8a232f97fb2
---

# Claude Duet Safety, Privacy, and Security

The article describes the safety and privacy design of Claude Duet as a proactive agent: significant actions (sending sensitive messages, payments, deletions) require user approval, and sensitive information is handled in two tiers — 'never share' and 'share with consent'. Passwords, login tokens, and the browser are isolated from the model, with credentials passed via a separate machine the model cannot access; the browser runs in a dedicated virtual machine that returns only page text and screenshots. Testing includes eval tasks, red-teaming, external penetration testing, and a vulnerability bounty program.

## Practical use

Readers can learn the product's approval workflow, credential isolation architecture, and sensitive information handling, useful for evaluating adoption or borrowing agentic security design ideas; there is also a public bug bounty on HackerOne for reporting vulnerabilities.

## Evidence and limitations

The content is an official self-description of product mechanisms, with some features still being tuned (approval frequency, login methods, sensitive-information classifier accuracy), and the blog itself acknowledges checks can produce false negatives or positives. Security claims are design goals, not independently verified results.

[Source](https://claude.com/resources/articles/claude-duet-safety-privacy-and-security)
