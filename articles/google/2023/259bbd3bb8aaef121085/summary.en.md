---
article_id: 259bbd3bb8aaef121085
source_content_hash: 85339e7c168ef42c72fe8f88fb0b8aba664a460e50df8e8ae9dd7f81445f13af
source_summary_hash: 8f025406a4b2b2dc5939625a2829aa374dbb7649a5edf61b8b97698eb1ec1ad3
generated_at: '2026-11-16T11:42:58+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: allow any internal app, but still limit the installation of third-party
  apps
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:42:59+00:00'
  input_hash: 366cbce9ffb018ad8afea7f4e128fa931046b74d6e273012fc1f89c13cbf7d2a
---

# Allow users to install and run all internal Marketplace apps

Google Workspace introduced an admin setting that lets users install and run any privately published internal Marketplace app while third-party apps remain restricted. The setting was off by default and could be enabled in the Admin console Marketplace app settings; organizations using API controls for user-data access were also advised to check the Trust internal apps setting.

## Practical use

Admins could distribute internally built apps and add-ons in one step instead of managing each app on an allowlist, while retaining restrictions on third-party apps.

## Evidence and limitations

This is a historical feature announcement from October 2023; the blog gives no adoption or measured security-effect data.

[Source](https://workspaceupdates.googleblog.com/2023/10/allow-users-to-install-and-run-internal-apps.html)
