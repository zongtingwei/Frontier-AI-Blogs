# Google Meet uses ultrasonic proximity detection for automatic room check-in

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-08-04

The blog described Meet using ultrasonic signals from conference room hardware, detected by a laptop microphone in the pre-join screen, to identify the room and highlight the Companion mode entry point. Joining through that entry point enabled automatic check-in to the corresponding room to reduce steps and audio feedback; users with dynamic tiles enabled would also be prompted to use Face Match to display their names. Proximity detection was enabled by default at the time and could be disabled per device.

## Practical use

For attendees bringing laptops into conference rooms, it could guide entry through Companion mode and reduce the steps required to select a room and check in manually.

## Evidence and limitations

Support was limited to Meet on the web in Chrome, with detection restricted to the pre-join screen and a brief period after entering Companion mode. Detection did not operate on the g.co/present or g.co/companion pages themselves. Only certified peripherals had been officially verified, with no performance guarantee for others. Manual check-in remained available if automatic check-in failed, and the post provided no detection accuracy measurements.

[Source](https://workspaceupdates.googleblog.com/2025/08/automatic-room-check-in-in-google-meet.html)
