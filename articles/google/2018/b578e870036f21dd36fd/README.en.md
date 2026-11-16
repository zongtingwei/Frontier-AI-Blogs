# G Suite Adds Three New Delegated Gmail Admin Privileges

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-01-08

The blog announced that G Suite super admins could delegate three new Gmail privileges to other users without granting super admin status: (1) Email Log Search, for tracking message delivery, viewing policy impact on email flow, and identifying connecting server IP addresses; (2) Access Admin Quarantine, letting users allow or prohibit quarantined messages without viewing or changing quarantine settings; (3) Access Restricted Quarantines, limited to quarantines where the user is in the reviewers group. Delegation was done via CREATE A NEW ROLE in the Admin console under Services > Gmail.

## Practical use

Helps G Suite admins distribute email security operations (log search, quarantine review) to non-super admins, reducing over-granted privileges.

## Evidence and limitations

Published January 2018 for both Rapid and Scheduled Release tracks and all G Suite editions, with full rollout in 1–3 days and admin-only impact; a historical report, current behavior should be checked against current documentation.

[Source](https://workspaceupdates.googleblog.com/2018/01/gmail-delegated-admin.html)
