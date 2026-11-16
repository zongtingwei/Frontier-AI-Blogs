---
article_id: 2a52c07f0a6a1f0d8029
source_content_hash: fb55a235db217f781992ad386e427f9211133c05353c344a59dc1c7de99ec2fd
source_summary_hash: 90d9750c5270d09f9c7d6a1c2d1304b1909a91ec3213f28b08e2cbeebcb79f92
generated_at: '2026-11-16T12:42:49+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: used exclusively for classic Hangouts and Hangouts Meet in G Suite
  domains
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:52+00:00'
  input_hash: db1b7f6ed936d7ad054cc950cb93c5cbb5dba7d23e7521d8fc1c449f7def6fbc
---

# Dedicated Hangouts Meet IP addresses

The blog announces that G Suite adds a range of official, fixed IP addresses used exclusively for classic Hangouts and Hangouts Meet, allowing admins to identify G Suite video conference traffic and deprioritize Hangouts traffic from consumer accounts. The document suggests opening Meet's TCP and UDP ports for these IPs, avoiding tunneling or DPI for them, and providing the shortest path to the internet to reduce latency. The old IP addresses stop being used on February 14, 2019.

## Practical use

Enables admins and network operators to update firewall and network configurations, open ports for Meet traffic, skip tunneling or DPI, and optimize paths to reduce video conferencing latency.

## Evidence and limitations

Intended for admins and network operators only, with no end user impact; this is a January 2019 announcement, and since the change might interfere with previously configured network optimizations, the IP list must be obtained from the Help Center.

[Source](https://workspaceupdates.googleblog.com/2019/01/dedicated-hangouts-meet-ip-addresses.html)
