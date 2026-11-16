# Join Google Meet calls from third-party video conferencing systems more easily

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-03-01

The blog announced two improvements: with third-party conferencing hardware and a third-party calendar service, users can join Meet calls with one click from the device; with Google Calendar, SIP meeting codes can be automatically added to new Calendar events. This leverages Meet's SIP URI support so third-party hardware can more easily find and join Meet calls; the feature was available for all domains at launch.

## Practical use

Admins can configure interoperability between room hardware and Meet, reducing manual SIP entry and improving the third-party device join experience.

## Evidence and limitations

Off by default; requires downloading and installing the Pexip Infinity gateway, enabling Meet interoperability in the Admin console, and choosing long meeting IDs; a gateway license from Pexip or a partner is required; works only for users with interop enabled; no end-user setting.

[Source](https://workspaceupdates.googleblog.com/2021/03/join-google-meet-calls-from-third-party.html)
