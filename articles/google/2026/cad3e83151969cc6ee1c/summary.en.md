---
article_id: cad3e83151969cc6ee1c
source_content_hash: 2fa2a3a7e538d56e19603f824f4abe2920188a19b63363bdeb2c7260e3cfaab9
source_summary_hash: f99bda461f3b69b82b4f2a9eb8607fb83c8cf844b0f51e039831e67182f99d19
generated_at: '2026-11-16T11:12:37+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Decoupled DiLoCo continued the training process after the loss of entire
  learner units
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:37+00:00'
  input_hash: f6cdf144adac4722118b8d11638f5b8cf167bc40aaf774a87ea65eb794a98dba
---

# Decoupled DiLoCo enables low-bandwidth, fault-tolerant distributed training

Google DeepMind's Decoupled DiLoCo builds on Pathways and DiLoCo, dividing training into asynchronously communicating compute islands whose failed units can drop out and later rejoin. The official report says Gemma 4 tests maintained greater cluster availability under failures without changing benchmark performance; a 12-billion-parameter model trained across four US regions at 2–5 Gbps more than 20 times faster than conventional synchronization, and TPU v6e and v5p could be mixed.

## Practical use

It provides an architecture and experimental reference for using idle or heterogeneous compute across regions, reducing wide-area bandwidth requirements, and isolating hardware failures.

## Evidence and limitations

The bandwidth and failure-scaling charts use simulated training, while other results come from official tests on particular models and infrastructure. They do not establish equivalent gains for arbitrary models, networks, or hardware combinations.

[Source](https://deepmind.google/blog/decoupled-diloco)
