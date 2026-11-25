---
article_id: b3db646d86cce70fafc8
source_content_hash: 5cdad2209830056c5ff8fa02ed319ac0770e06a610d8b60208f981bda7bf9bd6
source_summary_hash: 71fb1ffe70b37d071f5b250b7018f638686b70585d2fd56c5fd8486a841e9c8a
generated_at: '2026-11-25T00:47:29+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: use Claude artifacts to create, run, and share desktop apps
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-25T00:48:16+00:00'
  input_hash: a553c20d901bb6b9fe5cc453d75640a276c34a2a0480a8607907b28c492e70aa
---

# Turn artifacts into Mac and Windows apps

Claude introduced the "Install as app" beta, letting users install artifacts as Mac and Windows desktop apps with their own icons and windows, notification support, menu bar/system tray items, and automatic updates after artifact edits. Permissions come in three tiers: default (equivalent to browser capabilities), app permissions, and full computer access; app permission requests require user approval, and Team and Enterprise admins can control the toggle. Anthropic demonstrated example apps including the Linnet image editor, Sift file organizer, and Tern terminal.

## Practical use

Shows how to install frequently used artifacts as desktop apps: after updating Claude for Mac/Windows, choose "Install as app" from the Share menu, with no packaging, signing, or API key required; useful for checking plan availability and permission configuration.

## Evidence and limitations

The feature was in beta: unavailable to HIPAA-ready organizations and hybrid deployments, disabled by default on Enterprise until an owner enables it, and apps require an internet connection and Claude sign-in to open. Claude Docs, Slides, and Sheets cannot be installed; app requests to Claude count against plan usage limits; Anthropic does not review apps, and full computer access is limited to self-built or in-organization apps.

[Source](https://claude.com/resources/articles/install-as-app)
