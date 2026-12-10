---
article_id: 2e27d6ad349b22c17485
source_content_hash: 90328e90f2fcffb646ff58e64015f8a83482570834b9296586aa8c20a46fb80c
source_summary_hash: 9a1e225d21a501d57ad97809d6d335fee958ecd2ed3eb1f754389b9baf275c1e
generated_at: '2026-12-10T07:39:42+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Saved settings are kept, so a blocked tool or connector stays
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-10T07:39:42+00:00'
  input_hash: cfd2ca0b6175a88fc7083be12ee35c060b10531c58e091a08e3105a13098e7f3
---

# Microsoft 365 connector write tools to turn on by default

Starting December 9, write tools that were previously off by default and had not been blocked by an administrator would gradually turn on with “Always ask” for eligible Team and Enterprise organizations that first added the Microsoft 365 connector before November 9. Blocked tools and connectors would remain blocked. If a tool was set to “Always allow,” Claude could use it without asking first, including in “Automatically approve” mode and some scheduled tasks. Administrators could review and block tools in Connectors; saving immediately enabled unblocked tools and could reactivate members’ earlier Always allow choices.

## Practical use

Organizations can inventory write permissions before the change, block unwanted tools, and review existing automatic approvals to reduce unexpected write operations.

## Evidence and limitations

The change applied only to the specified plans, connector-addition dates, and unblocked-tool cohort. Always allow could bypass human confirmation, so scheduled tasks and similar scenarios required separate permission-risk review.

[Source](https://claude.com/changelog/microsoft-365-write-tools-turning-on)
