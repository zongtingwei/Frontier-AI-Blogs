---
article_id: 1befe089905a70d75131
source_content_hash: 06a14b50540c7931d9e38ead24892ed4f4b70380bad68507f48eb28799c93010
source_summary_hash: 09375a0a41d0bb589998f2206579727e6558a5ed7de3cf5a79d97ac6ea0ad81c
generated_at: '2026-11-16T12:54:03+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: will now show user custom fields from the domain directory
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:54:03+00:00'
  input_hash: e17f5111b83802837ed79dc121db75283f7aadf0a4e28092f5c5a719d423f04c
---

# User Custom Fields from the Directory Coming to the Google Contact Manager

The blog announced that user custom fields from the Google Apps domain directory would be shown to users in the Contact Manager at contacts.google.com, respecting administrator-set permissions: fields visible only to admins and specified users stay restricted, while domain-wide visible fields are shown to users in the domain. Admins can create fields via the Directory API (available in Python, Go, Java, Apps Script, PHP, and more) and control visibility with the readAccessType property. Limitations at the time: Google Apps Sync for Microsoft Outlook users would not see custom fields in the Global Address List, and the new Google Contacts preview did not yet support custom fields.

## Practical use

Helps admins plan how to define and authorize custom fields in the directory (such as projects, teams, languages) so domain users can find this information directly in contacts.

## Evidence and limitations

Information comes from a 2016 official launch blog describing the feature at that time; the listed limitations (not visible in GAL, unsupported in the new Contacts preview) reflect the state then, not any later resolution.

[Source](https://workspaceupdates.googleblog.com/2016/03/user-custom-fields-from-directory.html)
