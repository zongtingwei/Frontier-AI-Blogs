---
article_id: bb905868f4a42f728416
source_content_hash: e427eeed22c964a340fb483a529d3997e0513e5c81ce28c6c9774374452b8177
source_summary_hash: 471a1acd6f16abdc189ae7393278f1006026c3fc435eacec0ce020c762f48eb5
generated_at: '2026-11-16T11:31:33+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Specific application-level policies will still take precedence, allowing
  for granular control where needed
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:31:37+00:00'
  input_hash: 238444131fad0e5f5df246033971a540005b0b55363e619e00b0915582693a63
---

# Default context-aware access policies for SAML applications

The blog introduced a global context-aware access (CAA) policy for organizational SAML applications that automatically covers apps without individually assigned policies, while existing application-level policies retain precedence. Default policies support Monitor and Active modes, enforcement-event audit logs, and remediation messages for users; the feature itself was off by default and required activation at the organizational-unit or group level, with both release tracks announced as available at the time.

## Practical use

Provides a common access baseline for managing SAML applications at scale while preserving application-level exceptions. Administrators can use monitoring and audit logs to phase in policies.

## Evidence and limitations

Configuration is administrator-only and eligibility covers Enterprise Standard/Plus, Education Standard/Plus, Frontline Standard/Plus, Enterprise Essentials Plus, and Cloud Identity Premium. A default policy does not mean the feature is automatically enabled, and the source provides no measured security outcomes.

[Source](https://workspaceupdates.googleblog.com/2026/05/default-CAA-for-SAML.html)
