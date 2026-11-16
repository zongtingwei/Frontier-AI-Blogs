# Increased Visibility into Gmail Rate Limiting

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-08-27

The blog explained that when Gmail rejects incoming messages because of an unusually high receiving rate, administrators can receive a list of affected users and rejected-message counts if Gmail rejects 25 or more messages for one recipient within an hour. Administrators must enable the rate-limiting email alert and can use Email Log Search to investigate causes and take appropriate action.

## Practical use

Helps administrators identify users affected by mail rate limiting and investigate possible attacks or configuration errors with message logs.

## Evidence and limitations

Notifications require the administrator to enable the relevant email alert, and the threshold is at least 25 rejected messages for one recipient within one hour. The article did not say that the alert automatically removes the limit or restores rejected messages.

[Source](https://workspaceupdates.googleblog.com/2018/08/increased-visibility-into-rate-limiting.html)
