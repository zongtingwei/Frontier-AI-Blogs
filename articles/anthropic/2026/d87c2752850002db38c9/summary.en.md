---
article_id: d87c2752850002db38c9
source_content_hash: ea5926408eb782228b729f7921dffede7e4b32aeb0ccb74869de3236bae431b6
source_summary_hash: c8ea805027b3875085e5ce849a96820b15dd2da05a836c2d4f4876cd543262c3
generated_at: '2026-12-04T12:15:43+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Sensitivity label blocking is now generally available on the Enterprise
  plan
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:44+00:00'
  input_hash: c4f538e1f40de8561b56812466bb85c783a443d6c6c408dc9186430d00424972
---

# Blocking files and email by sensitivity label becomes generally available

The blog announced general availability of sensitivity label blocking on the Enterprise plan. Organizations can select Microsoft Purview labels to block so Claude will not read labeled files and email in the Microsoft 365 connector, or in Word, Excel, PowerPoint, and Outlook when members sign in with an account in their Claude organization. The setting is off by default and is enabled by an Owner under Organization settings > Data and privacy > Blocked sensitivity labels; it applies to everyone using the connector with an account from the Microsoft tenant, including people outside the Claude organization.

## Practical use

Enterprise administrators can centrally specify sensitivity labels that Claude must not read, adding a data-protection layer for Microsoft 365 and Office application integrations.

## Evidence and limitations

This is a best-effort filter dependent on labels reported by Microsoft. It does not cover all files or surfaces and should not replace organizational access controls. It is unavailable to some organizations, including those with HIPAA enabled; the Help Center details unchecked items and other eligibility restrictions.

[Source](https://claude.com/changelog/sensitivity-label-blocking-generally-available)
