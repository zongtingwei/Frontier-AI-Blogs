---
article_id: 69a4b6701973d66c6581
source_content_hash: a76620dd2987e272e313bb0d5e472590a6aa3b482e5a558f418ee761313dcc32
source_summary_hash: 52e5dd3f3843f5d46b13c45cddf56ffba97eabc9bdc9fdb25d3ab0ba18921ae0
generated_at: '2026-11-16T12:43:22+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Calendar Interop will now use a restricted set of known IPs to communicate
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:43:22+00:00'
  input_hash: 5f880db40ba532e7fb2b5fa879449f9a8be8bb5c43ca33ea08482e11814a704d
---

# Calendar Interop Now Uses a Restricted Set of IPs

The blog announced that Calendar Interop, which enables availability lookups between Google Calendar and Microsoft Exchange, now communicates with Exchange servers using a restricted set of known IPs. This lets customers block all incoming traffic to their on-premise Exchange servers (e.g., via a firewall) except requests originating from Calendar Interop. The IPv4 and IPv6 address list is in a Help Center article.

## Practical use

Admins can configure firewall rules based on the published IP list to tighten inbound access in G Suite–Exchange coexistence environments, improving security.

## Evidence and limitations

Impact is admins only; available to all G Suite editions with a 1–3 day full rollout; the IP list should be taken from the Help Center as published at that time.

[Source](https://workspaceupdates.googleblog.com/2018/05/calendar-interop-now-uses-restricted.html)
