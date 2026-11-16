---
article_id: fc619ea19015dd38276e
source_content_hash: f4d0251d52d706426c6a26ac08b40c316d6826b95deb279dc964d0befb7ff7ea
source_summary_hash: f1c3a3f8a8ac2006372d3e4dbb6ea2e691f2ec88acc97587b1f194c3b35107fd
generated_at: '2026-11-16T12:50:22+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: When auto-provisioning is enabled for a supported third-party application
  any users created modified or deleted
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:50:22+00:00'
  input_hash: 86497453d12d0a5e5e873dc5a6e6141363bec0d6a0d26adcd4379334906608a7
---

# Automatic User Provisioning for Three Additional Applications

G Suite added automatic provisioning support for Boomi, Keeper, and SpaceIQ. When enabled, users created, modified, or deleted in G Suite are automatically added, edited, or deleted in supported third-party applications; the feature is off by default and can be enabled at the organizational-unit level.

## Practical use

Administrators can manage user lifecycles across multiple SaaS applications centrally, reducing duplicate work and configuring synchronization according to edition support.

## Evidence and limitations

Only administrators are affected. Education, Business, and Enterprise customers can enable provisioning for all supported applications, while Basic, Government, and Nonprofit customers can enable it for up to three applications. The source describes a February 2019 G Suite rollout.

[Source](https://workspaceupdates.googleblog.com/2019/02/automatically-provision-users-with.html)
