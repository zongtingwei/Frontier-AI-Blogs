# Protecting Domain Email Reputation with Automatic Suspensions for SMTP Relay Abuse

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-01-24

Google announced that after February 6, if abuse of SMTP relay to send spam or malicious email continued for 24 hours after notification, the flagged user would automatically be suspended from sending messages to protect the domain’s email reputation. Super administrators would receive affected-user lists, investigation steps, and remediation guidance, and could re-enable accounts in the Admin console after identifying the spam source.

## Practical use

Domain administrators could use this process to handle SMTP abuse, identify affected accounts, and reduce damage to domain reputation.

## Evidence and limitations

The blog describes a 2017 G Suite suspension and notification process; it gives no false-positive rate, recovery time, or later policy changes.

[Source](https://workspaceupdates.googleblog.com/2017/01/protecting-your-domain-reputation-from-smtp-relay-abuse.html)
