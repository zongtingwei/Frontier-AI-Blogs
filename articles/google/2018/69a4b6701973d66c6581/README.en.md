# Calendar Interop Now Uses a Restricted Set of IPs

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-05-29

The blog announced that Calendar Interop, which enables availability lookups between Google Calendar and Microsoft Exchange, now communicates with Exchange servers using a restricted set of known IPs. This lets customers block all incoming traffic to their on-premise Exchange servers (e.g., via a firewall) except requests originating from Calendar Interop. The IPv4 and IPv6 address list is in a Help Center article.

## Practical use

Admins can configure firewall rules based on the published IP list to tighten inbound access in G Suite–Exchange coexistence environments, improving security.

## Evidence and limitations

Impact is admins only; available to all G Suite editions with a 1–3 day full rollout; the IP list should be taken from the Help Center as published at that time.

[Source](https://workspaceupdates.googleblog.com/2018/05/calendar-interop-now-uses-restricted.html)
