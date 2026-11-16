---
article_id: 778c112521f798ded549
source_content_hash: 2ea5cd89bd1d0fe7c9aba8d867db490d13ecc0e2bfbae7d4c299c1d7450f4cfe
source_summary_hash: 6e4b66b9ec0bebf1bfabc756d2e76532247b1f9aff1b828ecd58f13c99027ce0
generated_at: '2026-11-16T12:44:27+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Service Accounts and OAuth 2.0 tokens are now used for data migration
  authorization
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:30+00:00'
  input_hash: 3503725de41fcba13c518ce2b893aedd527d8bc863d7a8fc8778f1172463f41a
---

# Updated Version of Google Apps Migration for Microsoft Exchange (GAMME)

Google announced an updated GAMME release: migration authorization moved to Service Accounts and OAuth 2.0 tokens (replacing OAuth 1.0), mail migration and label creation switched to the Gmail API (replacing Email Migration API v2 and Email Settings API), reserved labels gained an underscore prefix, and detection of nonexistent users or authorization issues was improved. Fixes included crashes from label names over 225 characters, subfolder messages in Deleted Items not marked as Trash in Gmail, and others.

## Practical use

Helps admins understand the authorization and API changes, label naming rules, and fixed issues when migrating from Exchange to Google Apps, aiding migration planning and troubleshooting.

## Evidence and limitations

Based on a 2015 official announcement reflecting features as they existed then; impact limited to admins, with full rollout within 1-3 days.

[Source](https://workspaceupdates.googleblog.com/2015/11/updated-version-of-google-apps.html)
