---
article_id: 20dd42cd8f9ded0558e6
source_content_hash: 967c5e16635da2d592fe35012ef9ac8ea271178be2f7c3807b2e6af6e4513d70
source_summary_hash: 4d0bfb59e5ec5d1a2e27f048a557ff532cd7ad0f009c8679ba3eec0360940df0
generated_at: '2026-11-16T11:28:06+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Right now we are auto-enrolling Google accounts that have the proper
  backup mechanisms in place
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:28:07+00:00'
  input_hash: 02a8ab472fb74a3646a44d35494a570c29b521e3c99bf64f8ff8aa60a0f83701
---

# Google expands two-step verification, password management, and token-based sign-in

The blog describes Password Manager, iOS autofill, and password access within the Google app, and reports daily security checks on 1 billion passwords. Google planned at the time to automatically enroll an additional 150 million users in two-step verification by the end of 2021 and require 2 million YouTube creators to enable it; it also expanded access through built-in phone security-key capabilities and introduced One Tap and Google Identity Services for token-based sign-in to partner websites and apps.

## Practical use

Useful for understanding the roles of password storage and autofill, second-factor authentication, and third-party token-based sign-in, as well as the prerequisites for enabling security protections by default at scale.

## Evidence and limitations

The additional 150 million users represented a planned target at the time. Automatic enrollment applied only to accounts with appropriate backup mechanisms; the article acknowledges that existing two-step verification options were not suitable for everyone and provides no measured reduction in attacks.

[Source](https://blog.google/innovation-and-ai/technology/safety-security/making-sign-safer-and-more-convenient)
