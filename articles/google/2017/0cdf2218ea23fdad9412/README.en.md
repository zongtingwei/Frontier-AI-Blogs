# Google Cloud Services Will Switch Certificate Authorities

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-06-02

The blog announced that Google Cloud services would gradually begin using a different Certificate Authority. Because common Android, Chrome OS, Windows, macOS, and iOS systems and browsers already trusted the CA, most G Suite customers were expected to see no impact. Systems using custom certificate trust stores could be affected if they were not updated; rollout was scheduled to begin no earlier than June 12, 2017 and continue over the following months.

## Practical use

Administrators could review custom certificate trust stores, verify that systems trusted the new CA, and follow the recommended actions in the Google Cloud Platform post.

## Evidence and limitations

The expectation that most customers would be unaffected was an official projection rather than an environment-by-environment verification. The date could change, so administrators were told to monitor the release calendar.

[Source](https://workspaceupdates.googleblog.com/2017/06/google-cloud-services-are-switching.html)
