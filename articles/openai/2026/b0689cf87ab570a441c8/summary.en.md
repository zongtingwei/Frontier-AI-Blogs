---
article_id: b0689cf87ab570a441c8
source_content_hash: 54eb3789af64bc45df644ca51ee21473b8a7f0fce0e31896156f1e3df5dd7261
source_summary_hash: 47eb4a5ecc50de167f0919dff154fada7a4b5af3253e7cc1af1fe133f20ca874
generated_at: '2026-11-24T06:04:38+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: blocked a Java4Shell exploit attempt against a running Elasticsearch
  service
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:05:35+00:00'
  input_hash: e8ddf549c6a01c45ca1840fc1a1addd912302d371a8f5d64c5da02a373e38ee3
---

# OpenAI and Cisco introduce Shirudo

OpenAI and Cisco jointly released Shirudo, an open-source runtime protection tool that uses eBPF to deploy temporary protections called shields on Linux systems, blocking exploit paths without patching or rebooting. In the official report, the team used Codex to generate a shield for the Java4Shell vulnerability—adding input checks to the Java Base64 decoder attached to a running Elasticsearch process—which rejected malicious input without service disruption in controlled testing. The tool includes cryptographic signature verification, eBPF verifier checks, and TPM hardware-level logging, with code released under the BSD 2-Clause license.

## Practical use

Useful for learning how eBPF can temporarily mitigate Linux vulnerabilities without service restarts; ops and security teams can test shield signing, loading, and verification via the official VM quickstart and Isovalent hands-on lab, or view the GitHub code to contribute.

## Evidence and limitations

The Java4Shell blocking result is vendor self-reported from controlled tests and does not demonstrate general effectiveness against all vulnerabilities or in production. Shields are only a temporary measure while waiting for permanent patches, and some capabilities (such as agent-generated protections) remain in the design stage.

[Source](https://openai.com/index/introducing-shirudo)
