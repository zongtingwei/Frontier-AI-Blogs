# Identity Verification to Keep Accounts Safe

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2014.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2014-05-19

The blog describes an account-protection feature for suspicious logins: even if someone has a username and password, the user may be asked to verify identity by entering a phone number; users without a phone number set up will see an option to add one. Users with 2-Step Verification enabled are unaffected, while users signing in through SSO may see the setup prompt but will not be challenged at that time; the feature was to roll out gradually to Rapid and Scheduled release domains.

## Practical use

The feature adds phone-based identity verification after a suspicious login is detected, helping reduce the risk of account hijacking.

## Evidence and limitations

This was a gradual rollout described at the time, and verification depends on a phone number. Users could skip setup but might be asked to add the number later. The original text provides no interception, false-positive, or security-effect measurements.

[Source](https://workspaceupdates.googleblog.com/2014/05/identity-verification-to-keep-your.html)
