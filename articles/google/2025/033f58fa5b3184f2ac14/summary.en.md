---
article_id: 033f58fa5b3184f2ac14
source_content_hash: 35a536576f5d34b09cc9f24ffb550a9e754c912887da483130a00eef2bdea8e1
source_summary_hash: 8db075662f2eacc6db6bd553afef6f0fd59da7b67e7738762c3d22a1e6481485
generated_at: '2026-11-16T11:38:41+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: 'Admins can now use the API to audit more settings, specifically:'
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:38:41+00:00'
  input_hash: 39bfda57f727f1a504928f89bfd718f87b73b8e5ec5a5bdb573362ac30456120
---

# Google Workspace Policy API reaches general availability with broader security auditing

The blog announced that the Policy API had moved from open beta to general availability, allowing super admins to programmatically read Workspace service-level settings and rules, with added auditing support for Calendar, Gmail, and 2-Step Verification settings. ScubaGoggles had released a version using the API to assess tenant configurations against CISA security configuration baselines, and the open-source management tool GAM also supported the interface.

## Practical use

It supports centralized security configuration inventories and automated baseline checks, reducing the need for administrators to inspect settings across multiple console pages.

## Evidence and limitations

It was available to all Google Workspace customers at the time, but use required super admin privileges. Configuring settings through the API remained a future release plan; comparison against configuration baselines does not establish system security, and the post provided no evaluation of protection against attacks.

[Source](https://workspaceupdates.googleblog.com/2025/02/policy-api-general-availability.html)
