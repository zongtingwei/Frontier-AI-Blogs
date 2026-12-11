---
article_id: ff44cc3820ae7773cbd1
source_content_hash: 581c74a38d1138f806c061497ddfbf92a4b113a026a4d7ab8e45eba675782622
source_summary_hash: fb41517b419c3989d8a3768cfda93cc4cdfecac22bc71c30d57836155919c794
generated_at: '2026-12-11T03:01:25+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: There's nothing to turn on, and because labels come from each uploaded
  file itself
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-11T03:01:25+00:00'
  input_hash: 68d7b356dc81c459de1ad0a450489806febf95c1b66c8a8c3f193f53491ef599
---

# Compliance API Beta Displays Microsoft Purview Sensitivity Labels

The blog announced that the Compliance API beta could display Microsoft Purview sensitivity labels on Word, Excel, PowerPoint, and PDF files uploaded by members to a chat or project. Labels came directly from each uploaded file, requiring no feature activation or Purview setup. For example, the Activity Feed upload event for a spreadsheet labeled Confidential could include that label's ID, while file metadata and chat message endpoints could also return labels for files in chats.

## Practical use

Allows compliance teams to associate existing sensitivity classifications with uploaded content within activity-audit and file-metadata workflows.

## Evidence and limitations

The feature was in beta and limited to the listed file types and API contexts. It exposed existing labels rather than automatically classifying files, changing labels, or enforcing remediation policies.

[Source](https://claude.com/changelog/compliance-api-sensitivity-labels-beta)
