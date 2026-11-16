---
article_id: 7055b66dde30ecc4b7aa
source_content_hash: b6b024588524c72c80ca542122b6fb3df3d75444beb5fcbb4b03d38b3704bbdd
source_summary_hash: a64ad3b2fda6f3f23741308d43b50427c90a123b5fa641e1e4800f4ef51659b4
generated_at: '2026-11-16T11:33:24+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Requests expire after three days if not approved.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:33:24+00:00'
  input_hash: e788f3e4c2e8000cae51d60d1f909159a56755f178784f08a210ecf4ab17db84
---

# Google Vault adds multi-party approval for exports

The blog introduced multi-party approval for creating exports in Google Vault: when enabled, an export initiated through the Vault interface requires approval by another authorized administrator in the Admin console before execution. Approvers can be super administrators or administrators with the delegated role and receive email notifications; requests expire after three days without approval, and Vault approval can be enabled independently of other settings.

## Practical use

Useful for establishing a two-person review process for sensitive data exports and assigning approval responsibilities through role delegation.

## Evidence and limitations

The feature is off by default and requires an eligible license and at least two super administrator accounts. Eligible editions are Enterprise Standard/Plus, Enterprise Essentials Plus, and Education Standard/Plus. API-triggered exports do not require multi-party approval. The explicit addition is approval for creating exports; the security description does not establish protection for all searches or deletions.

[Source](https://workspaceupdates.googleblog.com/2025/12/protect-vault-actions-multi-party-approvals.html)
