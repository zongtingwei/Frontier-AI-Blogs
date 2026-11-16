---
article_id: 930bcfdda7b878d7e4a3
source_content_hash: c357a33a68c4a75009874c6040ef2aac4d430fe7b823fba8f15bd2472db00502
source_summary_hash: 7107e3b5fb251d3ade0e5382ca0f9fdfc76ee2eddf12d9b2a8b0d5959e0ecb37
generated_at: '2026-11-16T11:33:23+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Exchange actual media for simulation purposes and to generate real-world
  network load
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:33:23+00:00'
  input_hash: bd45e4b3ad8a7be06b30df402c69a091d6d5b02a43f3074019352209790c0284
---

# Google Meet introduces Silent Test for large-scale eCDN configuration validation

The blog introduced Silent Test mode: viewers play media served by Google's servers while clients build a peer network, exchange actual media, and generate network load to simulate eCDN delivery. Administrators can validate peering policies and network configurations using real users and devices, with labeled test statistics and connectivity issues available in Meet Quality Tool; the official claim of up to 95% bandwidth savings describes eCDN capability, not a test result for this mode.

## Practical use

Useful for checking peer connectivity and bandwidth issues across large or geographically distributed networks, providing real network data to inform eCDN policy adjustments.

## Evidence and limitations

The mode is off by default and requires initial eCDN setup. Simulation still creates real network load and is not impact-free. The announcement specified a gradual rollout starting December 15, 2025, with up to 15 days for visibility, limited to Enterprise Standard, Enterprise Plus, Enterprise Essentials Plus, and Education Plus.

[Source](https://workspaceupdates.googleblog.com/2025/12/validate-meet-ecdn-configuration-silent-test.html)
