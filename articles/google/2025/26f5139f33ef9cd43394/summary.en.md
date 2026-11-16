---
article_id: 26f5139f33ef9cd43394
source_content_hash: 5777c1b4e515fded16b6911e3055b6b82d601869582c825cdfa27187ae796c67
source_summary_hash: 2c888dd1a32d52bd1a4a7cfa2003f52ede259b5c557e9df72b5dd3e7f76078dd
generated_at: '2026-11-16T11:39:15+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Use a Chromium-based browser with third-party cookies enabled. Incognito
  mode and blocking cookies
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:39:15+00:00'
  input_hash: 53667a42ee044f51d0b4c1d50da7ee3f1bf663b5a0509ad169c34bd8ae8c4211
---

# Google Sites adds support for embedding sign-in-required AppSheet apps

The blog announced support for embedding sign-in-required AppSheet apps in Google Sites through iframes, whereas previously only public apps were supported. Users could interact with apps directly on a Sites page while retaining AppSheet authentication and policy rules, and creators could disable embedding; the update covered all Google Workspace editions with AppSheet Core and was available to both Rapid Release and Scheduled Release domains at publication.

## Practical use

Organizations could place business apps inside intranet portals or knowledge bases, reducing switching between site and app tabs.

## Evidence and limitations

Authenticated apps could only be embedded in Google Sites, while public apps remained embeddable on any website. A Chromium-based browser with third-party cookies enabled was required; incognito mode, blocked cookies, incomplete iframe visibility, or excessive zoom could impair operation.

[Source](https://workspaceupdates.googleblog.com/2025/03/embed-authenticated-appsheet-apps-in-google-sites.html)
