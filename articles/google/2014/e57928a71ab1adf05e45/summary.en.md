---
article_id: e57928a71ab1adf05e45
source_content_hash: d4bdb8d1766a2ebf675794b7812918fe526b07cc02716ef5ba5df135db462625
source_summary_hash: 539072bc19a6377864f7ed3dc2344f04ee1c536b0c0496608900766b5512257b
generated_at: '2026-11-16T12:45:06+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Once a user manually sets their profile discoverability setting (off
  or on), that setting persists
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:45:08+00:00'
  input_hash: 4330b2e403a0d5f9a4b72e115bb6e1e51b25ee11cc981b9e173c0939b122c837
---

# Admin Default Setting for Google+ Profile Discoverability

The blog announces that Google Apps admins can set the default state of profile discoverability for their domain via a control in the Admin console, available to customers who enabled Premium Features and checked by default (profiles discoverable in public web searches). At launch, all users with discoverability on get the admin default, while users who explicitly turned it off are unaffected; going forward, once a user manually sets their discoverability, that choice persists even if the admin default changes. If the admin default is off, Google+ leverages contact sharing so co-workers in the same domain can still be suggested in autocomplete results.

## Practical use

Helps admins understand the scope and user-override rules of this default setting, using provided examples to determine when user settings change; useful for planning in-domain profile privacy policies.

## Evidence and limitations

Only for Business, Education, and Government editions with Premium Features enabled; the contact-sharing suggestion requires the admin to have enabled contact sharing for services such as Gmail.

[Source](https://workspaceupdates.googleblog.com/2014/03/admin-default-setting-for-google.html)
