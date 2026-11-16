---
article_id: 3d38a3503fc3c544f0af
source_content_hash: cd14cbb8b1a45785b68a1d82c71f8411c5a8a9a04e92142cb07130641fc7a621
source_summary_hash: 886a3f369eb0b1d7c85a33a0432091e98a9ce8da4c542bd7b8e93b7c8f69f0a1
generated_at: '2026-11-16T12:41:56+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we’ll begin removing the setting to
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:57+00:00'
  input_hash: c685ecd9ee4488029a84920516c090847bb658ca65fe2528908231a7df13193e
---

# Limiting Access to Less Secure Apps to Protect G Suite Accounts

Google announced that starting October 30, 2019, it would remove the "Enforce access to less secure apps for all users" setting from the Admin console (gone by end of year). Domains with that setting selected would automatically switch to "Allow users to manage their access," with the account-level toggle on by default for active LSA users; users who hadn't used LSAs recently would have it turned off, re-enabling at myaccount.google.com/lesssecureapps. The rationale: LSAs use only username and password, making accounts vulnerable to hijacking, so OAuth is recommended.

## Practical use

Admins can learn how the enforcement setting removal changed defaults, and the migration advice: use OAuth-based protocols like OAuth IMAP, whitelist apps, and review alternatives to LSAs.

## Evidence and limitations

Published in 2019 and describes the G Suite settings and migration plan at that time; for apps without OAuth support, users still need to enable the account-level LSA setting or contact the developer.

[Source](https://workspaceupdates.googleblog.com/2019/07/limit-access-LSA.html)
