---
article_id: d9b93c92dfb6c94a30f5
source_content_hash: 8a8a6d97f5fc824f3f17ec0072960a70567f10e50f96981ea67cac74cfd99b32
source_summary_hash: fbfbfb234e4d24e0879f27a7171751639065d4bbe79ad625b41ac1666a67eb2f
generated_at: '2026-11-16T12:53:47+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Google Apps Directory Sync will be known as Google Cloud Directory
  Sync
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:50+00:00'
  input_hash: 6ea25d9de1cf8974608fa28376fe305ad603e27fa29e35cd8275148598a515d2
---

# Google Cloud Directory Sync v4.4.19: new name and updates

Following the September 2016 introduction of the Google Cloud brand, the blog announces that Google Apps Directory Sync is rebranded as Google Cloud Directory Sync (GCDS). Version v4.4.19 adds an interface showing only sync features supported by the domain type, uses Java JRE v1.8 (TLS v1.2 by default for HTTPS), and includes an updated EULA. Fixes cover proper group membership additions on initial sync, correct default password provisioning, improved SMTP test error messages, random passwords set only on first sync, and other issues.

## Practical use

Helps admins understand the changes under the new GCDS name and decide whether to upgrade for TLS v1.2 and the list of sync fixes.

## Evidence and limitations

Admins only, with admin action required per the official note; fix behavior depends on the actual release.

[Source](https://workspaceupdates.googleblog.com/2016/10/google-cloud-directory-sync-v4419-new.html)
