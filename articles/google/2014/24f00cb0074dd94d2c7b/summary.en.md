---
article_id: 24f00cb0074dd94d2c7b
source_content_hash: 719a04262c9ae5ad587ca736a4a9b63ff5069b188d6656d00993dbede16055b6
source_summary_hash: 96585a264461078763d943c0a2f12d71a57a08ebc03baddf5ad0678a9dc756c6
generated_at: '2026-11-16T12:53:21+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We’re providing an API so that extensions can support a variety of
  enrollment protocols
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:23+00:00'
  input_hash: 89771ea1447b32e072a3d0d9154a3db804ca2f67dd4c8d26177866484f73ed57
---

# Simpler client certificate management on Chrome devices

The blog announces an easy way to provision and manage client certificates across a fleet of Chrome devices, for organizations requiring certificates for EAP-TLS 802.1x WLAN or wired networks and mutual TLS protected web resources. Google is providing an API so extensions can support a variety of enrollment protocols and workflows, while ensuring the private key is TPM backed and never leaves the device. The extension and EAP-TLS network configuration can be pushed via the Admin console.

## Practical use

IT admins can learn how to deploy client certificates and EAP-TLS network configurations at scale via the Admin console, plus the extension API enrollment workflows.

## Evidence and limitations

The TPM-backed private key guarantee reflects the September 2014 official report; the supported enrollment protocols are not listed in the blog.

[Source](https://workspaceupdates.googleblog.com/2014/09/managing-client-certificates-on-chrome.html)
