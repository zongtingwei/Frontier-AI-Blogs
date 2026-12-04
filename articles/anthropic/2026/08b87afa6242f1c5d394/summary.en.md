---
article_id: 08b87afa6242f1c5d394
source_content_hash: 787876a561096ba14bff274284fba9fd1ddfdbd5d8367f77c04378ce0d1adfb5
source_summary_hash: bbc6d6da160c14383cc0ee5deff4b01c1ab078ce9d13e39bf6fdb574d13216a2
generated_at: '2026-12-04T12:15:40+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: The first time an HTTPS site tries to reach an app on your computer
  or a device
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:40+00:00'
  input_hash: 580892509dd6ab8c20c6f19b6c33ef054fd085c341ea78a0e2d5ca9eca803e18
---

# Claude Desktop Browser Adds Per-Site Local Network Access

The blog announced that Claude Desktop's built-in browser allowed users to grant sites access to their local network. The first time an HTTPS site tried to reach an app on the computer or a device on the network, the user decided whether to allow it; the choice remained in a per-site Local network access setting in the browser menu. Admins on third-party deployments could block devices with builtinBrowserBlockedDomains.

## Practical use

Users can control whether a site may connect to local apps or network devices and revise the saved per-site choice. Admins of third-party deployments can also configure domain-based restrictions.

## Evidence and limitations

The described prompt applies to HTTPS sites. The admin restriction can block devices but cannot block local apps.

[Source](https://claude.com/changelog/desktop-local-network)
