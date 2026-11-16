# Securely Migrate Existing Encrypted Messages to Gmail CSE

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-03-21

Administrators can migrate encrypted emails from Microsoft 365, Microsoft Exchange, or Virtru into Gmail client-side encryption (CSE) using the S/MIME format. The process supports imported S/MIME messages, a Virtru utility for encrypting plain-text Vault or Takeout archives, and bulk import of other plain-text email archives as S/MIME; the utility supports Windows, Mac, Linux, PST, and Mbox.

## Practical use

Useful for organizations consolidating sensitive mail archives while retaining S/MIME messages and fitting the migration into Gmail CSE privacy and compliance workflows.

## Evidence and limitations

The feature was limited to Enterprise Plus, Education Standard, and Education Plus. For Microsoft 365 or Exchange migration, certificates had to match those in Microsoft, and Gmail API, Gmail CSE, and the corresponding certificates had to be configured first. Web and Android were available at the time; iOS was still in extended rollout.

[Source](https://workspaceupdates.googleblog.com/2024/03/migrate-existingencrypted-messages-to-Gmail-CSE.html)
