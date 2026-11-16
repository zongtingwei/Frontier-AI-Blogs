# Ensuring Google Vault Captures All Domain Emails

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-10-28

The blog reminds administrators to enable comprehensive mail storage because the setting is off by default. When enabled, copies of messages sent or received in the domain are stored in users' Gmail mailboxes, so Vault retention policies, holds, searches, and exports include them, including messages sent by Calendar, Drive, and other G Suite services; end users need no action.

## Practical use

Useful for G Suite administrators who need complete email retention, compliance search, or export coverage; the setting can be enabled and checked by organizational unit in the Admin console.

## Evidence and limitations

This describes a G Suite setting from a 2019 blog. Comprehensive mail storage is off by default, and Vault is limited to the listed G Suite editions or add-on licenses. A Calendar “Email Guests” message is not stored when the user does not send a copy to themselves and comprehensive mail storage is disabled.

[Source](https://workspaceupdates.googleblog.com/2019/10/gmail-vault-comprehensive-mail-storage.html)
