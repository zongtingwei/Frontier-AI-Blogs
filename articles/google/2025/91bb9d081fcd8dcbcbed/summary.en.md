---
article_id: 91bb9d081fcd8dcbcbed
source_content_hash: bb3e2b153cacac067f867568bfbcc3270150760fbfb116b9dd01fa8d696c9baa
source_summary_hash: 150d113607bfb40a994f7638dde7f867d651f200aa3aa65cbb2c45fa3aebf4ea
generated_at: '2026-11-16T11:38:52+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: The service also manages encryption of SDP offers/answers using encryption
  keys that are never made available
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:38:52+00:00'
  input_hash: 618f71811057cd93dbfc5f2a2ae238c3445f83723224100dff9390ecf48ff107
---

# Google Meet eCDN On-Premises API Protects Livestreaming Network Information

The blog introduced Google Meet's eCDN On-Premises API, enabling a customer-supplied service to replace IP address information with text labels and encrypt SDP handshakes; keys would not be provided to Google, and any decryption required by client peers would occur inside the customer's network. This design allowed the tracker service to optimize peer connections without accessing internal IP addresses or subnets, supporting peer-assisted livestream delivery in sensitive environments. It was announced for all Workspace customers, with an extended rollout beginning January 9, 2025, potentially taking longer than 15 days.

## Practical use

Provides a technical reference for organizations evaluating Meet livestream deployments with internal network confidentiality requirements, clarifying the roles of a customer-operated service, grouping labels, and key management.

## Evidence and limitations

Administrator configuration and a customer-supplied supporting service were required. Bandwidth reduction was described as a potential benefit, without measured savings or an independent security assessment; the privacy assurances were Google's explanation of the architecture.

[Source](https://workspaceupdates.googleblog.com/2025/01/google-meet-ecdn-on-premises-api.html)
