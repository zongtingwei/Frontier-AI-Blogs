---
article_id: c509e93e1ab61b041b09
source_content_hash: 9e4af850a58df00063e7d247cba4d2fbad4f463cdbee0d1b7cf888362df88d1f
source_summary_hash: acd8b3d25ec7d01c049d819b2c1553536b285184e9ad3a0ba1396512ab432704
generated_at: '2026-11-16T12:44:03+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: user-friendlier text, as well as translations into the user's language
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:05+00:00'
  input_hash: 0222a06ac15082d5daf15c188a26666db58d886595c2425531a86ccaba569807
---

# Gmail's Revamped Bounce Messages and Message Headers

The blog announced two user-facing Gmail support improvements: bounce messages now use friendlier text with translations into the user's language (if set on the account), with the original bounce message still shown below; and message headers in Show Original now display key information such as Message Id, SPF and DKIM status in an easy-to-read table, with links to download the original message and copy to clipboard, while the original header remains below the table.

## Practical use

Admins and users troubleshooting mail delivery can interpret bounce reasons and verify SPF and DKIM status more quickly, reducing the need to manually parse raw headers.

## Evidence and limitations

Show Original launched September 27 and bounce messages on December 13, 2016, to both Rapid and Scheduled release; translations depend on the account language being set.

[Source](https://workspaceupdates.googleblog.com/2016/12/support-your-gmail-users-more-easily.html)
