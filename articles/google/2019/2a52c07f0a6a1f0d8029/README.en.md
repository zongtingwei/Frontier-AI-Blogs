# Dedicated Hangouts Meet IP addresses

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-01-31

The blog announces that G Suite adds a range of official, fixed IP addresses used exclusively for classic Hangouts and Hangouts Meet, allowing admins to identify G Suite video conference traffic and deprioritize Hangouts traffic from consumer accounts. The document suggests opening Meet's TCP and UDP ports for these IPs, avoiding tunneling or DPI for them, and providing the shortest path to the internet to reduce latency. The old IP addresses stop being used on February 14, 2019.

## Practical use

Enables admins and network operators to update firewall and network configurations, open ports for Meet traffic, skip tunneling or DPI, and optimize paths to reduce video conferencing latency.

## Evidence and limitations

Intended for admins and network operators only, with no end user impact; this is a January 2019 announcement, and since the change might interfere with previously configured network optimizations, the IP list must be obtained from the Help Center.

[Source](https://workspaceupdates.googleblog.com/2019/01/dedicated-hangouts-meet-ip-addresses.html)
