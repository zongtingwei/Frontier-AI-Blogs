# Block Access to Less Secure Applications in the Admin Console

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2015.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2015-09-15

The blog announced that Google Apps admins could block access to applications authenticating with plain passwords via the Admin console (Security > Basic Settings > Less Secure Apps Access), changeable at any time for the whole domain or specific organizational units. Existing customers defaulted to allowing access; when blocked, users would not see the option on their My Account pages and would get an error when accessing such apps. The blog also noted that blocking would disable Google Sync/ActiveSync and stop Application-Specific Passwords (ASPs) from working for 2SV users.

## Practical use

Admins can assess the impact of blocking less secure apps on mail clients and device sync, and plan transitions for users of dependencies like Windows Phone and iOS native mail before moving to OAuth 2.0.

## Evidence and limitations

Gradual rollout, with Google recommending two weeks for changes to fully propagate; blocking also disables Google Sync/ActiveSync and ASPs for 2SV users, requiring prior assessment. Content reflects the 2015 product state.

[Source](https://workspaceupdates.googleblog.com/2015/09/block-access-to-less-secure_15.html)
