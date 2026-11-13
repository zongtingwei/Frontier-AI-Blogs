---
article_id: a2a811b50a4c64f58274
source_content_hash: bc0478b0d4ca42115df2f47964e389df8e913a38439c43c4076871169fe08be5
source_summary_hash: 99dbb14b1468b6b75f610ce540b2951aa0754c008aa155a6bae5834b8dd9e820
generated_at: '2026-11-13T10:48:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: MRC takes the packets from a single transfer and sprays them across
  hundreds of paths
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:58+00:00'
  input_hash: 0e239762ce2aea93ca9b269f760b9e30bc57f0f7ea98d15ed3571b145d9b4812
---

# Supercomputer networking to accelerate large scale AI training

OpenAI developed the MRC network protocol with several hardware and cloud partners and released its specification through the Open Compute Project. MRC combines multi-plane topologies, adaptive group multipath packet spraying, loss handling, and SRv6 source routing to reduce congestion and route around failures at microsecond scale, enabling two-layer switching fabrics for networks of hundreds of thousands of GPUs. OpenAI reports it was deployed on its largest GB200 training cluster and maintained training continuity through some link flaps and switch maintenance events.

## Practical use

Useful for studying network design for large-scale synchronous training, particularly how endpoint-managed failure bypass, a static control plane, and multipath transport jointly reduce tail latency and maintenance disruptions.

## Evidence and limitations

Results come from official deployment experience and depend on protocol-capable NICs, switches, and topologies. The article gives no unified end-to-end training speedup or energy-saving figures, and some failures still cause temporary slowdowns.

[Source](https://openai.com/index/mrc-supercomputer-networking)
