---
article_id: bd4deb6626943d4e76a4
source_content_hash: 8809e02640476e59b528fcbd71b14c380ac91075cb54fe38381b7a94984ff6b3
source_summary_hash: dd30e8296fd864ec028feca77f6fc22645796dbedc046b0e9b8da59639840c8e
generated_at: '2026-12-15T03:52:11+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: which sends model inference through a provider your organization configures
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-15T03:52:11+00:00'
  input_hash: 70d800afb9db0e14d9960fee2877ee37e607ce782f5872639f734db19d91f028
---

# Expanded Microsoft 365 Connectivity in Claude Desktop Third-Party Inference

The post announced support in Claude Desktop on third-party (3P) for SharePoint lists and HTML pages, OneNote, and sharing links through the built-in Microsoft 365 connector, plus coworker contact lookup in people search. This desktop deployment routed model inference through a provider configured by the organization. Admins controlled availability through the connector's scope setting, and confirmation was requested by default before a SharePoint list or page was changed or published. Enabling OneNote also required version 19.9903.0 on every organizational computer before admins added its new permissions.

## Practical use

Provides third-party inference deployments with a feature list, scope-based permission controls, change-confirmation behavior, and the client-version prerequisite for OneNote.

## Evidence and limitations

The scope was limited to Claude Desktop on third-party inference, with admin-controlled access. OneNote had an organization-wide client-version requirement, and no independent integration testing was reported.

[Source](https://claude.com/changelog/desktop-sharepoint-onenote)
