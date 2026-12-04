---
article_id: ba341b9c7961ff32d930
source_content_hash: c986e106d26d4f6074a84c8dd7d3ff5d23c32806fe6218017e607d46d59cab75
source_summary_hash: f46ba26469dc59cf6de819aced379108b5f99796f3e342653abac184674c49bc
generated_at: '2026-12-04T12:15:58+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Admins can now turn on sign-in for Claude Code and for the
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:58+00:00'
  input_hash: 65f75d270d39faa72d454b8f46efcd36bf0c786b58cfc96ac2ac7acd80fbbfe7
---

# Enterprise Admin Console Adds Claude Code and Microsoft 365 Add-ins

The blog reports that admins could enable organization sign-in for Claude Code and Claude for Microsoft 365 add-ins in the same console used for Claude Desktop, and manage their settings. After developers sign in through the terminal or VS Code, Claude Code applies the console settings as managed settings. While signed in, Remote Control, cloud sessions, voice mode, and connectors from their claude.ai account are unavailable. Organization sign-in is off by default, and console setup for these products is in beta for organizations that Anthropic has set up on the Enterprise Admin Console.

## Practical use

This supports planning unified sign-in and managed-settings deployment while addressing local developer configuration, member account choices, and data-routing implications in advance.

## Evidence and limitations

The console cannot require developers to sign in from Claude Code. If a computer already has any Claude Code managed setting, Claude Code ignores the console unless those settings name the organization. A local settings file can require sign-in but stops Claude Desktop on the same computer. Add-in settings apply only to members signed into the organization; members can change the connection or use another paid account, and with a personal plan, prompts and document content go to Anthropic. The add-in does not support Bedrock Mantle or custom Bedrock base URLs.

[Source](https://claude.com/changelog/enterprise-admin-console-adds-products)
