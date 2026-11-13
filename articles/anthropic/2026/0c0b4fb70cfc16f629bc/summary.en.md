---
article_id: 0c0b4fb70cfc16f629bc
source_content_hash: 9084609fc4df2959a3c18417c146c06d46cf60620540f50443bccba5da3214e0
source_summary_hash: d9a886f7e902fb0c7bdcc525d6b8222c29073cb25ab1ab607b57da6b1bbaeb5d
generated_at: '2026-11-13T10:43:28+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The check runs outside the model doing the work so instructions hidden
  in a page
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:11+00:00'
  input_hash: b62eb575db45a6b39eed47d3ad4064ee1831a3db14a79366cb8e380231f74623
---

# Claude Duet Safety, Privacy, and Security

The article describes how Claude Duet, in research preview, sets protections for continuously running, cross-account delegated tasks: important operations require approval, independent classifiers check action intent and outbound sensitive information, and some operations remain prohibited even when approved. Passwords, tokens, and browsers are isolated from the model, and users can view tasks, manage connections, and reset memory. Disconnecting an app does not automatically clear remembered information, and the company acknowledges that sensitive information detection still produces false negatives and false positives.

## Practical use

Suited to evaluating a personal agent's authorization boundaries, credential isolation, and privacy management, and to informing the design of approval workflows and post-disconnection data cleanup mechanisms.

## Evidence and limitations

This is an official description of architecture and testing, without quantitative results such as attack success rates or false positive rates. Some testing was still ongoing, and 1Password login was only a future plan at the time.

[Source](https://claude.com/resources/articles/claude-duet-safety-privacy-and-security)
