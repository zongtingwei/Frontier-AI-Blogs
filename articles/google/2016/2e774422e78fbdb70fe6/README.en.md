# Updates to Gmail’s SMTP Relay Abuse Detection

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2016.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2016-10-18

The blog announced that when Gmail detected a domain user abusing the SMTP relay service, administrators would receive a list of affected users and troubleshooting steps. Administrators were advised to scan all devices used by an affected user and change the user’s password to prevent continued abuse; the post warned that spam could damage the domain’s reputation with other mail providers and affect mail flow.

## Practical use

Useful as an incident-response reference for suspected SMTP relay credential compromise or spam, including account identification, device scanning, and password rotation.

## Evidence and limitations

The post described the first notification step and did not provide detection accuracy, false-positive rates, or later protective mechanisms. The recommendations are operational response measures and do not establish that all reputation damage can be prevented.

[Source](https://workspaceupdates.googleblog.com/2016/10/updates-to-gmails-smtp-relay-abuse.html)
