---
article_id: 9af74277b8abc422d2e6
source_content_hash: 22177984501aa87fde91736da52d71ab0af652e0e5896e1b87b879ded9e48161
source_summary_hash: 47791a03465dccc628718503e2da18f76a3b882ce428f4bb1b95ae31715ac1e9
generated_at: '2026-12-04T12:16:48+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Only direct members count, so nested groups from your identity provider
  are ignored
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:48+00:00'
  input_hash: 43b9696c5015691bcc53e7af2e3d34aa96a700445aff0896f6858fb7136fb3e5
---

# Claude Enterprise tests skill sharing with groups

The changelog introduces beta skill sharing with entire groups on Claude Enterprise, building on existing project sharing. Organizations can share with their existing groups, and access follows membership changes but counts only direct members, ignoring nested identity-provider groups. Groups are admin-only by default; administrators must configure discovery, sharing, and member visibility and enable Share with groups under Plugins & skills, while custom roles must also grant members permission.

## Practical use

This supports group-based skill distribution and access administration, with explicit setup requirements for administrators.

## Evidence and limitations

The feature was in beta, nested groups do not confer access, and custom roles may impose additional permission requirements.

[Source](https://claude.com/changelog/share-projects-and-skills-with-groups)
