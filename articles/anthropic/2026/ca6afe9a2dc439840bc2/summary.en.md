---
article_id: ca6afe9a2dc439840bc2
source_content_hash: 61cbf0e94ae06c8145ef8589ee7ca6b8eb1028a5ae582a85cc3ba71c1172e3c1
source_summary_hash: 04026865dc2b2ded37875813b43fcf5d5af871cf7ffc50df20cd4e6c7f839fb1
generated_at: '2026-12-12T02:41:16+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: people can direct Claude to read pages, click, type, and fill in forms
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-12T02:41:16+00:00'
  input_hash: e4a948d5de6c04a632acd142de3c0c7126c7d411351c4ca4ae819fa22f71485b
---

# Built-in Browser for Claude Desktop on Third-Party (3P)

The changelog introduces a built-in browser, off by default, for Claude Desktop on third-party (3P), letting users direct Claude to read pages, click, type, and fill in forms. Once enabled, a Browser pane lets users sign in and approve sites, after which Claude can work on pages as they appear to those users, including pages behind sign-in; admins can choose which sites Claude may open.

## Practical use

It gives enterprise admins a way to configure browser-based work and restrict the sites Claude can access.

## Evidence and limitations

It applied only to the third-party edition, with model inference routed through an organization-configured provider. Enabling it required setting builtinBrowserEnabled to true in managed configuration and restarting the app, or using the Enterprise Admin Console; the post does not establish support in other editions.

[Source](https://claude.com/changelog/desktop-3p-built-in-browser)
