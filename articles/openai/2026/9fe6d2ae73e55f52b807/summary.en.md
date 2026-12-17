---
article_id: 9fe6d2ae73e55f52b807
source_content_hash: d4834a9e22e1abc7bc08bbd150098ba3f34f63eea0c8e9d7ddf371304717984c
source_summary_hash: 568b15228390244e9dea48b5fe1e937e9ebb4ba47af7c39142eaea84fa3977ca
generated_at: '2026-12-17T05:41:03+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Embedded assessments give independent experts deep access to a lab's
  internal models
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:42:44+00:00'
  input_hash: 1cdb5a586339888aa0941a6abf30126c5e7eb6ed3d794aada7322f96e2b1a749
---

# Our first phase of embedded assessments

OpenAI announced first-phase embedded assessment agreements with four independent evaluators—Apollo Research, METR, Transluce, and Goodfire—granting external experts deep access to internal models, training checkpoints, code, monitoring systems, and researchers to evaluate alignment and safeguards. The division of labor is explicit: Apollo tests whether models could covertly subvert developer intent and whether safeguards can detect such behavior; METR focuses on alignment evaluations and stress-testing monitoring for the largest RL training runs; Transluce reviews the quality and coverage of post-training alignment evaluations; Goodfire uses its interpretability platform to aid training monitoring and debugging. The blog also published the assessment protocol, covering on-site secure environments, SSC oversight and dispute resolution, staff interviews and attestation mechanisms, conflict-of-interest disclosure, cooling-off periods, and responsible-disclosure delays.

## Practical use

Helps readers understand how embedded assessments work in practice: which safety claims each evaluator assesses, what internal resources they can access, and how access, oversight, publication, and disclosure processes are designed—directly useful for research safety governance and third-party evaluation design.

## Evidence and limitations

This is OpenAI's own account, and the assessments are at an early stage; the blog acknowledges unanticipated issues around technical access and evolving safety protocols. Transluce's roughly eight-week evaluation and METR's broader monitoring assessment are still to be mutually agreed, protocol terms may change with experience, and published reports allow OpenAI to remove confidential information or request delayed disclosure.

[Source](https://openai.com/index/our-first-phase-of-embedded-assessments)
