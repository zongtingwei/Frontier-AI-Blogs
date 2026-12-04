---
article_id: c16aee7d5fd4bea3762c
source_content_hash: 1d109ba518aafe09485c6ab9b9a679cb66b5bbc6f4e8134f0869e972127b1019
source_summary_hash: ec2ada52328f59f6a1311afc77964b3c7b2af7e1d9f0fdd20ab366f21302f478
generated_at: '2026-12-04T12:16:55+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: share a plugin with specific people in your organization, the same
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:55+00:00'
  input_hash: 9b1aab2f349b67fcb2f07ffc702db4521102a33961ec5f278bded49c112e48b1
---

# Plugin sharing within Claude organizations

Users could share plugins they uploaded or created with specific people in their organization, using the same mechanism as skill sharing. Plugin sharing was generally available on Team and Enterprise plans in Claude apps, while Enterprise organizations could also share with groups after an admin enabled it. Person-level sharing followed the skill-sharing setting, so enabling skill sharing also enabled plugin sharing with people. Skill sharing was off by default for organizations with HIPAA readiness or other regulated configurations.

## Practical use

It helps teams reuse internally created plugins under existing sharing controls and lets Enterprise admins govern group sharing.

## Evidence and limitations

The scope covers specific people within an organization and eligible Enterprise groups, not public or cross-organization sharing; regulated organizations should check the default settings.

[Source](https://claude.com/changelog/share-plugins)
