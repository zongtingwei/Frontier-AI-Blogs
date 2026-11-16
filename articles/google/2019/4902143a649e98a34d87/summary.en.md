---
article_id: 4902143a649e98a34d87
source_content_hash: 15e3fbb3218acdf22d20b115faf21500270d98fd175e3d1a3a8828910af5f453
source_summary_hash: a8d05a42247d10e68b993fa8319ba38cac08d8d8fe2b04c97ed21ea918bcfa06
generated_at: '2026-11-16T12:42:14+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: import and analyze data from Zendesk in Google Sheets with a new data
  connector
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:17+00:00'
  input_hash: f5ebd6630f10a9a5cef0a64b0bf9f8c799ef01782cc98712943b10ce427353f8
---

# Data Connector for Zendesk Available as a Google Sheets Add-On

The Data Connector for Zendesk add-on became available in the G Suite Marketplace, enabling users to import and analyze Zendesk data in Google Sheets. Users can search Zendesk tickets and return results to Sheets, list tickets and metrics, load previous searches, and refresh existing query results; new searches allow selecting fields to import and setting query conditions.

## Practical use

Useful for teams using Zendesk for support and customer engagement to load ticket data into Google Sheets for analysis and to save reusable query configurations.

## Evidence and limitations

The add-on extracts data via the Zendesk API; at the time, changes to the data were not reflected back in Zendesk (one-way). If an organization allows only whitelisted Marketplace apps, admins must whitelist the add-on first.

[Source](https://workspaceupdates.googleblog.com/2019/11/zendesk-dataconnector-sheets.html)
