---
article_id: 447aff15a00ad923c39a
source_content_hash: eda8f70f3e7c0f83b29054482fd9409158cb73d4b397c85497880f85f5b9eb0d
source_summary_hash: 5c9c3a9bcb31122c2ad23847ca3207b2bfecaddf4121e8e6b5e664e41b2d0f62
generated_at: '2026-12-04T12:17:21+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Claude Enterprise admins can manage member spend limits and approve
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:21+00:00'
  input_hash: 14d82ea3756b287ace495fd2185b27025a550bf9df7889c2350d94136b3d67bf
---

# Claude Enterprise Admin API Supports Spend Limits

The post announced that Claude Enterprise admins could manage member spend limits and approve or deny increase requests through the Admin API, enabling integration with their own approval tools, and that these features had moved from public beta to general availability. Admins could read each member's effective limit, its source, and month-to-date spending, and set or clear per-user overrides; the API was limited to Claude Enterprise organizations, with the Primary Owner creating an Admin API key with spend limits scopes.

## Practical use

Organizations could incorporate member-limit queries, overrides, and increase approvals into their own automated workflows while retaining information on limit sources and monthly spending.

## Evidence and limitations

Access was restricted to Claude Enterprise organizations and required a suitably scoped key from the Primary Owner; no endpoints, request formats, default amounts, or approval timelines were supplied.

[Source](https://claude.com/changelog/spend-limits-api)
