---
article_id: 6307bf55ce48fdc29579
source_content_hash: 15187d7fa848b08cf8dace4490e25b4ad5f31886b012142c6862a76b0ddab008
source_summary_hash: 1aa931dc33b08a7d5339b4b770a5db6b754c679eb95f11497cb4ed5fcef145cb
generated_at: '2026-11-16T11:52:57+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: A new right-click menu to easily view a recipient's full name and email
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:53:01+00:00'
  input_hash: b59fbce0e5d171da9d7ec86b352325cbb8e2ea50283d7e0549fd9eeb62722221
---

# Visual Updates and Improvements for the To, Cc, and Bcc Fields in Gmail

The blog announces multiple Gmail improvements to the To, Cc, and Bcc fields: a new right-click menu to view a recipient's full name and email, edit display names, copy addresses, and open information cards; avatar chips for recipients; highlighting of external recipients (previously uncontacted externals also show a warning banner); a checkmark indicator for duplicate recipients; and email format validation preventing incorrectly formatted strings from becoming recipient chips. Different domains within the same organization are no longer marked as external. Chrome extensions depending on the current compose UI need compatibility checks.

## Practical use

Users can manage recipients more accurately, spot external recipients, and avoid format errors; developers maintaining Chrome extensions that depend on the Gmail UI can test integrations on Rapid release test accounts before broader rollout.

## Evidence and limitations

The display-name editing menu is not available to Education Fundamentals, Education Standard, Education Plus, or Teaching and Learning Upgrade customers; validation only checks email format, not address validity.

[Source](https://workspaceupdates.googleblog.com/2021/10/visual-updates-for-composing-email-in-gmail.html)
