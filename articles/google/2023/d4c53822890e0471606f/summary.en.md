---
article_id: d4c53822890e0471606f
source_content_hash: ff3ae509ffd61da9c007419962afcf62497b2ea519c9322b382593f8e2775d1b
source_summary_hash: ed71cda911e4acdbfbd211abababd6e2f05203756700f5195ea0e3e1f2212c86
generated_at: '2026-11-16T11:43:28+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Admins can now use context-aware access to block users' access to Workspace
  Applications via other Google
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:43:28+00:00'
  input_hash: 2801160387541d753dcd576b1a32dd50eb945b3463de91ab7a942149efc8c10d
---

# Set Context-Aware Access Policies for Applications Accessing Workspace APIs

The blog introduces context-aware access controls that let administrators block users from accessing Workspace applications through other Google first-party or non-Google third-party applications. Access levels can be based on user identity and request context, including location, device security status, and IP address, extending controls to APIs requesting Google Workspace core data.

## Practical use

Administrators can use these policies to restrict internal and third-party application access to Workspace data and help protect against data exfiltration.

## Evidence and limitations

The blog stated that the feature was available at that time for Enterprise Standard, Enterprise Plus, Education Standard, Education Plus, and Cloud Identity Premium customers. End users needed no action and would see a blocked message when conditions were violated.

[Source](https://workspaceupdates.googleblog.com/2023/08/context-aware-access-policies-for-first-and-third-party-applications-workspace-apis.html)
