---
article_id: 6811d2f75939d5b60b9c
source_content_hash: f817343e80f37e70e0582e8465089085650dea1edb68887ee005fb37ddfb6d7e
source_summary_hash: 7d77aaacfc2830f540ee409017eec78dba1f8d16203143a3f5e9ffd005d1ab05
generated_at: '2026-11-16T12:58:57+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: 'Performance improvements: overall sync is between 7x - 14x faster'
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:58:57+00:00'
  input_hash: 5357c62cde56fd0f88e84e981e1f7d65506efecd67e703b7c27f6f7f7a129466
---

# Google Apps Directory Sync Updated with Performance and Sync Enhancements

A new Google Apps Directory Sync version added several improvements. The official report claimed that overall synchronization was 7x to 14x faster and introduced Suppressed Domain for User Profiles and support for multiple LDAP attributes for givenName and familyName. It also added request throttling for serverbusy errors during Profile and Contact sync, a suspend limit for UserSync, and an option to flush the cache from the config-manager interface.

## Practical use

Directory administrators could use these options to improve synchronization efficiency and manage LDAP mapping, server-busy retries, user suspension limits, and cache maintenance.

## Evidence and limitations

The 7x to 14x improvement was a self-reported overall range with no test environment, data scale, or baseline; the blog also gives no detailed compatibility information for the individual features.

[Source](https://workspaceupdates.googleblog.com/2011/06/updated-version-of-google-apps_30.html)
