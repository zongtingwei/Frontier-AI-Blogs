# Google Meet eCDN On-Premises API Protects Livestreaming Network Information

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-01-09

The blog introduced Google Meet's eCDN On-Premises API, enabling a customer-supplied service to replace IP address information with text labels and encrypt SDP handshakes; keys would not be provided to Google, and any decryption required by client peers would occur inside the customer's network. This design allowed the tracker service to optimize peer connections without accessing internal IP addresses or subnets, supporting peer-assisted livestream delivery in sensitive environments. It was announced for all Workspace customers, with an extended rollout beginning January 9, 2025, potentially taking longer than 15 days.

## Practical use

Provides a technical reference for organizations evaluating Meet livestream deployments with internal network confidentiality requirements, clarifying the roles of a customer-operated service, grouping labels, and key management.

## Evidence and limitations

Administrator configuration and a customer-supplied supporting service were required. Bandwidth reduction was described as a potential benefit, without measured savings or an independent security assessment; the privacy assurances were Google's explanation of the architecture.

[Source](https://workspaceupdates.googleblog.com/2025/01/google-meet-ecdn-on-premises-api.html)
