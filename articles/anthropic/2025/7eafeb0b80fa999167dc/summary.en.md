---
article_id: 7eafeb0b80fa999167dc
source_content_hash: 012f3cee8b73d4116f9092018919a4a3bb91a4e37480b03be22d7ae4a763102c
source_summary_hash: 1b7c3063f0afc9ea16508ce2e23e800d3539b55b819718b0edda4fef4bd19fd1
generated_at: '2026-11-13T10:46:46+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The guiding principle behind Confidential Inference is that sensitive
  data should remain encrypted
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:18+00:00'
  input_hash: b1b088d61e01eaadbba52c0f869cd2839d92ada13c3ff9494307cf0de86112a1
---

# Confidential Inference via Trusted Virtual Machines

The article describes a confidential inference approach explored by Anthropic and Pattern Labs, aiming to keep user data and model weights decrypted only during necessary, restricted processing steps. The design isolates a small trusted loader from most inference services, using signed programs, boot measurements, and a key server to verify control over decryption, then returns encrypted results. Because accelerator and host support for shared encrypted memory was not yet mature, the approach at the time still relied on the compute provider to secure physical facilities and the virtual machine monitor.

## Practical use

Helps readers understand trust boundaries, remote attestation, and key-release mechanisms in inference systems, offering architectural research reference for sensitive data handling and model weight protection.

## Evidence and limitations

This is an early research design with no commitment to a specific product or deployment timeline; the text mainly discusses inference servers and does not expand on API server security, so it cannot be taken to mean the full service already has end-to-end confidentiality guarantees.

[Source](https://www.anthropic.com/research/confidential-inference-trusted-vms)
