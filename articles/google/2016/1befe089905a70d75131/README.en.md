# User Custom Fields from the Directory Coming to the Google Contact Manager

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2016.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2016-03-01

The blog announced that user custom fields from the Google Apps domain directory would be shown to users in the Contact Manager at contacts.google.com, respecting administrator-set permissions: fields visible only to admins and specified users stay restricted, while domain-wide visible fields are shown to users in the domain. Admins can create fields via the Directory API (available in Python, Go, Java, Apps Script, PHP, and more) and control visibility with the readAccessType property. Limitations at the time: Google Apps Sync for Microsoft Outlook users would not see custom fields in the Global Address List, and the new Google Contacts preview did not yet support custom fields.

## Practical use

Helps admins plan how to define and authorize custom fields in the directory (such as projects, teams, languages) so domain users can find this information directly in contacts.

## Evidence and limitations

Information comes from a 2016 official launch blog describing the feature at that time; the listed limitations (not visible in GAL, unsupported in the new Contacts preview) reflect the state then, not any later resolution.

[Source](https://workspaceupdates.googleblog.com/2016/03/user-custom-fields-from-directory.html)
