# Enhancements to the SMTP relay service

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2014.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2014-06-23

The blog announced several enhancements to the SMTP relay service: admins could configure multiple sets of authentication rules (e.g., always allow messages from one IP address, allow another only if TLS-encrypted, and require SMTP AUTH from another IP range); a newly supported SMTP AUTH method using Google application-specific passwords, available only to registered Google Apps users; a text description field for each IP address or range; and selective enable/disable of approved IP ranges.

## Practical use

Lets administrators set granular authentication and security policies for mail relay based on IP origin, managing access rules flexibly.

## Evidence and limitations

SMTP AUTH was at the time only available to registered Google Apps users; feature descriptions reflect the announcement date.

[Source](https://workspaceupdates.googleblog.com/2014/06/enhancements-to-smtp-relay-service.html)
