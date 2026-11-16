# Threading changes in Gmail conversation view

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-03-29

The blog describes changes to Gmail's message threading when conversation view is on: in addition to existing conditions (a reply, or same sender/recipients, same subject, within one week), an incoming message's Reference header, if present, must reference IDs of previous messages to thread. Two emails with the same subject from the same sender will no longer be threaded unless one explicitly references the other. On by default, with gradual rollout starting March 29, 2019.

## Practical use

Practical for developers of email notification systems: explains how to set matching subjects and reference headers so notifications thread in Gmail, or use different subjects and unique References values to avoid threading.

## Evidence and limitations

Only affects users with conversation view on; applies to Gmail on the web and mobile apps; describes behavior as of 2019.

[Source](https://workspaceupdates.googleblog.com/2019/03/threading-changes-in-gmail-conversation-view.html)
