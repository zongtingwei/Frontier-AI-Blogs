---
article_id: d12241f3503fda03f8ca
source_content_hash: edf038a5d41273f48982696b3f66487ecd12dbbbdf5e431461838d62ec6c9c7d
source_summary_hash: 59598c1c8c5bdb4124f9a8a09fb1fb600c8c83fed5bfe42f714580658223aea1
generated_at: '2026-12-04T12:18:54+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Claude won't read the content of Microsoft 365 files and email that
  carry them
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-04T12:19:50+00:00'
  input_hash: 876396aacd38dcdac4947ca5355281ca45afd4e3c2388bb9661b9df71d74fce7
---

# Block files and email from Claude by sensitivity label

Anthropic announced a public beta feature that lets organizations select Microsoft Purview sensitivity labels so Claude will make a best effort not to read Microsoft 365 files and email carrying those labels. It is rolling out gradually to Enterprise plans and requires an Owner to connect the Microsoft tenant in organization settings and add sublabels individually. Label blocking covers only Word, Excel, PowerPoint, PDF, and MP4 files in the connector, plus Word, Excel, PowerPoint, and Outlook plugin scenarios.

## Practical use

Helps enterprise admins understand how to configure Purview sensitivity label blocking in Claude, the setup steps and scope, and gaps to know before deployment (e.g., Teams and SharePoint pages are not covered).

## Evidence and limitations

The enforcement is best-effort: it relies on self-reported labels, so unlabeled or mislabeled content may not be blocked; HIPAA-ready configurations and some organizations are not yet supported; Claude may read blocked content if the plugin label list fails to load, and metadata like file names and email subjects may still be visible. The feature supplements rather than replaces an organization's own data protection controls.

[Source](https://claude.com/changelog/block-files-and-email-by-sensitivity-label)
