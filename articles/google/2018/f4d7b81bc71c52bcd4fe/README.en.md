# Controls for Google web session length and 2-step verification frequency

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-03-27

The blog introduces admin controls for setting the duration of Google web sessions, such as four hours, seven days, or infinite; users must re-enter their credentials when the duration ends. Admins can also decide whether to show the “Remember this computer” option or require a 2-step verification challenge every time users enter their passwords.

## Practical use

This helps organizations shorten or extend sessions according to security requirements and centrally control 2-step verification frequency.

## Evidence and limitations

Session settings apply to desktop web sessions and some mobile browser sessions, but not native mobile apps such as Gmail for Android and iOS. They apply only to domains where Google is the Identity Provider; SAML-federated domains were not supported at that time. The settings do not affect users who are not enrolled in 2-step verification.

[Source](https://workspaceupdates.googleblog.com/2018/03/control-session-length.html)
