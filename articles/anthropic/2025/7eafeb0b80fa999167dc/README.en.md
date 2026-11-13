# Confidential Inference via Trusted Virtual Machines

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-06-18

The article describes a confidential inference approach explored by Anthropic and Pattern Labs, aiming to keep user data and model weights decrypted only during necessary, restricted processing steps. The design isolates a small trusted loader from most inference services, using signed programs, boot measurements, and a key server to verify control over decryption, then returns encrypted results. Because accelerator and host support for shared encrypted memory was not yet mature, the approach at the time still relied on the compute provider to secure physical facilities and the virtual machine monitor.

## Practical use

Helps readers understand trust boundaries, remote attestation, and key-release mechanisms in inference systems, offering architectural research reference for sensitive data handling and model weight protection.

## Evidence and limitations

This is an early research design with no commitment to a specific product or deployment timeline; the text mainly discusses inference servers and does not expand on API server security, so it cannot be taken to mean the full service already has end-to-end confidentiality guarantees.

[Source](https://www.anthropic.com/research/confidential-inference-trusted-vms)
