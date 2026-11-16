# Disable SMS or Voice Codes for 2-Step Verification for More Secure Accounts

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-03-14

G Suite added an admin option to disable telephony-based 2-Step Verification methods, preventing users in the domain from using SMS and voice codes for two-factor authentication. Admins can apply the policy per OU/group via Admin console > Security > Advanced security settings; the policy is not enabled by default.

## Practical use

Admins can enforce stronger second factors such as security keys, Google Authenticator, or Google Prompt to improve account security. The blog notes admins should consult the Help Center to avoid locking out users whose only 2SV method is SMS/voice.

## Evidence and limitations

Admin-only configuration; not enabled by default. Users with SMS/voice as their only 2SV method will be unable to sign in once the policy is enforced, so a transition plan is needed.

[Source](https://workspaceupdates.googleblog.com/2019/03/more-control-over-2-step-verification-security-phone-sms.html)
