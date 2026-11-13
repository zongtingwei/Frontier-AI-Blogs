---
article_id: 8a91476189cc19d34a4f
source_content_hash: 13fd8b51487f67bd27d2260fbf4776e819fd3a5e5643cf7118b7871549f64e5f
source_summary_hash: dd54eb8f6a82e2a62ec67a05653a301043e193fd23d21c9986f76e3142f2c4cf
generated_at: '2026-11-13T10:46:47+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The outputs of this opt-in vulnerability scanner will be fully model-generated,
  without human review or triage.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:20+00:00'
  input_hash: 91a9cd7fed9bfccac00562274bda341b8ddfeafa0ec6c5c4de0796ac2fb7e188
---

# Launching an opt-in vulnerability-finding service for open-source software

The article introduces the then-new OSS Scanner, offering free model scanning to eligible, opt-in open-source projects, reporting findings with reproduction material and candidate patches when available, without human pre-review. The company reported that an early spot check covered 97 high or critical findings across 48 projects, of which 85 met coordinated disclosure standards, 11 were real but duplicates, and one was invalid. The service aims to ease the human triage bottleneck, while the existing human-reviewed disclosure process continues.

## Practical use

Helps open-source maintainers assess whether they can receive and verify raw model reports, and offers a design reference for reproduction material, patches and disclosure processes.

## Evidence and limitations

Early high-severity sample results do not represent all scan reports; candidate vulnerabilities are not confirmed vulnerabilities, and reports may misjudge threat models or overstate severity.

[Source](https://www.anthropic.com/research/launching-opt-in-vuln-finding-service-for-open-source)
