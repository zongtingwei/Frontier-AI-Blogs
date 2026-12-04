---
article_id: f0d84457b9dde10b6ee9
source_content_hash: 3e6ad6d256bcb4d05755a81b8f1d8efbbd48f4bde08f983fc092c6dc4e8c3e58
source_summary_hash: 8bce1844dbef9366626ea455d66a646d40bba44dc78023d57af9758f4e06e032
generated_at: '2026-12-04T12:18:54+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: instead of writing raw requests or working by hand
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-04T12:19:48+00:00'
  input_hash: c4a387f5a334100ff52fb18d7ffa0a89fe704461e47def65537a0cd2cb7c163c
---

# Manage your organization from the ant CLI or any SDK

Claude's official changelog announced that the Admin API is now callable via the ant CLI or the Python, TypeScript, C#, Go, Java, PHP, and Ruby SDKs (client.beta.organization), eliminating the need to write raw requests or configure things manually in the Claude Console. Coverage includes organization info, members, invites, workspaces, API keys, rate limits, service accounts, workload identity federation, and customer-managed encryption keys.

## Practical use

Administrators can automate organization management programmatically using a familiar CLI or SDK instead of configuring each item by hand in the Console.

## Evidence and limitations

Usage and cost reporting, Claude Enterprise user management, and analytics endpoints still only supported curl at the time. The content reflects the changelog as of that date; current feature status should be checked against the latest documentation.

[Source](https://claude.com/changelog/admin-api-in-cli-and-sdks)
