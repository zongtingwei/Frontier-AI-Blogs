# Google Meet hardware management adds monitoring for peripheral issues

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-06-21

The Google Meet hardware Admin console adds detection and monitoring for missing displays, controllers, default cameras, default microphones, default speakers, and default whiteboard cameras. These issues appear in peripheral status and the issue timeline, with email and SMS alerts supported; admins can also clear previously configured default peripherals from the device details page.

## Practical use

Admins can use the new statuses and alerts to identify missing room equipment sooner, investigate room health centrally, and remove incorrect default-peripheral settings when needed.

## Evidence and limitations

A missing-display issue should generally open only when the display is actually disconnected, but behavior can vary with manufacturers’ CEC implementations and should be tested. Missing-controller issues open only when no eligible touch controller or remote control is connected; rollout was staged, so issue data and alerts could be temporarily delayed.

[Source](https://workspaceupdates.googleblog.com/2023/06/monitor-more-google-meet-hardware-issues.html)
