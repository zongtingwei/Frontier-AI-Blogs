---
article_id: c5165e37bc780b41093c
source_content_hash: 413c46afe27e8b926cb500a1b154b0cdf4a79936d0ef83197a1ec0eb0661f1ab
source_summary_hash: f2e4a9da1d97a60564a129001a4691b4bf8eec0dd6cc13561fb88c3afc635f69
generated_at: '2026-11-16T11:27:42+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Soon we’ll start automatically enrolling users in 2SV if their accounts
  are appropriately configured.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:27:45+00:00'
  input_hash: 8f67854cd06e90320551af12cf079715cc8d225ee0677a731cb79ef5bd3f22a3
---

# Google advances its password-free vision through two-step verification and password management

The blog describes Google's plan at the time to automatically enroll appropriately configured accounts in two-step verification, using phone prompts, built-in Android security keys, and Google Smart Lock on iOS for a second identity check. Password Manager supported generating and autofilling unique, complex passwords, alongside security checks for compromised, reused, or weak passwords; a newly introduced feature allowed free imports of up to 1,000 passwords at a time, while password-free authentication remained a long-term vision.

## Practical use

Useful for understanding the distinct risks addressed by password management and a second verification step, and for considering designs that combine account checks, password migration, and phone-based verification.

## Evidence and limitations

Automatic enrollment was intended only for appropriately configured accounts and did not affect administrator choice for Google Workspace organizations. The article provides no quantitative evaluation of attack reduction and does not claim that passwords had been eliminated.

[Source](https://blog.google/innovation-and-ai/technology/safety-security/a-simpler-and-safer-future-without-passwords)
