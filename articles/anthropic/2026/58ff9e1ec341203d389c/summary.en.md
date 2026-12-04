---
article_id: 58ff9e1ec341203d389c
source_content_hash: 4335b745649fc3537d75f88d39d3c56a1e980c18c1c3c12ebc16e39f34616bce
source_summary_hash: 2ae4c51bcb240893cf9e724721a33f236c2a6b023ac6b9918bab961f79885fa4
generated_at: '2026-12-04T12:17:10+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: The add-on opens Claude in a sidebar next to your
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:10+00:00'
  input_hash: 195515358d68575079b223005b813cd84d84ba4249cd557a903d670502f15002
---

# Claude Works Inside Google Docs, Sheets, and Slides

The blog states that Claude for Google Workspace was in public beta on all paid plans, with an add-on that opens Claude in a sidebar beside a document, spreadsheet, or presentation. Claude can read the open file, see the selection, and make direct changes; in the default Ask before edits mode, each change appears as an approval card and waits for approval. Docs, Sheets, and Slides connectors, also in beta, work in the opposite direction by creating and editing Google files from a Claude chat. Administrators can deploy the add-on to a domain or selected groups through the Google Admin console; Team and Enterprise require an Owner to enable the connectors first, while Enterprise Compliance API, customer-managed encryption keys, and OpenTelemetry audit export also apply to the add-on.

## Practical use

This supports planning human-approved Google document editing workflows and organizational add-on deployment, connector enablement, and audit configuration.

## Evidence and limitations

Both the add-on and connectors were in beta and depended on paid plans. Connectors require the relevant administrator to enable them, and edits still require individual approval by default, so the blog does not establish support for unsupervised modification.

[Source](https://claude.com/changelog/claude-for-google-workspace-beta)
