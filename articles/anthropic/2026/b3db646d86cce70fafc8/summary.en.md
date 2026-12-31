---
article_id: b3db646d86cce70fafc8
source_content_hash: 06e5693e0f6e18e98fd1505d7b92ad67f490e33e4207d9a5d400250877f74872
source_summary_hash: 58ca187945a421f3f3edb2f37b3ec9800843133447fef45c6bbdc0aeb1dbc2b6
generated_at: '2026-12-31T05:26:52+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: it needs your permission before it can interact with your computer
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-31T05:27:56+00:00'
  input_hash: 8332ba97247c399d06b13be2cef24fe1fc7219c82808187dff50c532718a6ffc
---

# Turn artifacts into Mac and Windows apps

Claude has introduced a beta "Install as app" feature that lets users install frequently used artifacts as Mac or Windows desktop apps with their own icon and window, shareable with others. Apps can send notifications, live in the menu bar or system tray, and update automatically when the underlying artifact is edited. Permissions come in three tiers: default browser-only capabilities, controlled app permissions, and full computer access, with full access limited to apps created by oneself or members of the same organization and requiring re-authorization after each update.

## Practical use

Shows how to turn common artifacts (such as a calendar meeting-prep page or order shipment tracker) into standalone desktop tools: after updating the Claude desktop client, open the artifact and choose "Install as app" from the Share menu, with no packaging, signing, or API keys needed. Anthropic employees' example apps (the Wryneck image editor, the Phosphor file manager, etc.) are available as references.

## Evidence and limitations

The feature rolls out in beta by plan: Team has it on by default with full access off, Enterprise requires owner enablement, and HIPAA-compliant and hybrid deployments are excluded. App requests to Claude count against plan usage limits, opening an app requires being online and logged into Claude, Docs/Slides/Sheets artifacts cannot be installed, and Anthropic does not review apps before installation.

[Source](https://claude.com/resources/articles/install-as-app)
