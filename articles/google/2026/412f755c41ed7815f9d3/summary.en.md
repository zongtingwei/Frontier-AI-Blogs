---
article_id: 412f755c41ed7815f9d3
source_content_hash: 5e3c3116ac9c19a90d163723f4ae97d7d2367e91a1594829f31eb8bf50dc4583
source_summary_hash: 47e88cf188988c37f5e525ab2b3f62321197935de34c77374880a6b4e82995ea
generated_at: '2026-11-16T11:31:44+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: A single Google Workspace environment can connect to multiple external
  Microsoft Teams tenants via OpenHub
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:31:45+00:00'
  input_hash: badd6364030b1ede0b7071af3eac2bd3f7232a516ef474dc2e9df14639a22815
---

# NextPlane OpenHub Enables Google Chat Interoperability with External Teams Tenants

The blog announced that NextPlane OpenHub supported communication between Google Chat and external Microsoft Teams tenants, including presence, one-to-one and group chat, Channels and Spaces, file sharing, and meeting and call initiation; one Workspace environment could connect to multiple external tenants. The service used dedicated single-tenant deployment, could run in a customer-owned GCP project, and used customer-managed identities. Both sides configured it through their existing Google and Teams administration consoles, without a separate OpenHub administration console.

## Practical use

The announcement could inform evaluations of communication options for multi-company projects, customers, and suppliers, allowing users on different platforms to collaborate while maintaining connections through existing administrative interfaces.

## Evidence and limitations

Both administrators had to consent and register the enterprise application on their respective platforms, and separate NextPlane licensing was required. At the time, eligibility covered Business and Enterprise Starter, Standard, and Plus editions. Deployment convenience and data control were product descriptions, without independent security or performance evaluations.

[Source](https://workspaceupdates.googleblog.com/2026/05/google-chat-external-interoperability-with-Microsoft-Teams-via-NextPlane-OpenHub-is-now-available.html)
