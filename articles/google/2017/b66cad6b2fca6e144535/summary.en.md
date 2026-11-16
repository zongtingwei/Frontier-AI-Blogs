---
article_id: b66cad6b2fca6e144535
source_content_hash: 0b86c1bf728895b44bf2177b47eeb5cef018af06c8341ac6773fb56fe4ead69b
source_summary_hash: df14790a27cd72fa4cb08a514097a7ed328568c75e9fee3a8397d06cd9073dd6
generated_at: '2026-11-16T12:43:38+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a message’s post-delivery status will be listed in Email Log Search
  results
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:43:38+00:00'
  input_hash: c87a7af9b9d1d9ee0ffb0b32c58eddfba559f2edc78a8494cc3e5ab4a42b075c
---

# Gmail Email Log Search adds post-delivery message status

The blog announced that G Suite admins can now see a message's post-delivery status in Email Log Search results in the Admin console, including its current location, whether it has been read or deleted, and any assigned labels. Previously, admins had to contact end users or search their mailboxes to learn post-delivery status. For messages older than 30 days, a new "Older than 30 days" date range field is introduced, but it only retrieves post-delivery details and no other information.

## Practical use

Admins can help users find missing messages without contacting them directly; the linked Help Center articles explain how to interpret and view log result details.

## Evidence and limitations

Admin-only, available to all G Suite editions; for messages over 30 days old, only post-delivery details are retrievable, and delivery log date range options remain limited to 30 days.

[Source](https://workspaceupdates.googleblog.com/2017/09/see-status-of-gmail-message-after-its.html)
