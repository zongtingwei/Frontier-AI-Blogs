---
article_id: 5c3d93bd7160f244287b
source_content_hash: fc0ac1bfd261604e788741ffc0039719bd3a2c559f9f70b2831621330dbc3d1a
source_summary_hash: e05170adc69d1cb1085dc55e94d869bf60dda336c721b378ab21d09465b80a58
generated_at: '2026-11-13T10:48:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The relay does not decrypt media, run ICE state machines, or participate
  in codec negotiation.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:55+00:00'
  input_hash: e1f8bcebcda35d769e1a162e99fc528fe43affd9173b0a97d6a714ebfd9cd5e7
---

# How OpenAI delivers low-latency voice AI at scale

OpenAI rebuilt its WebRTC infrastructure for real-time voice, separating a lightweight UDP relay from transceivers that hold full protocol state, to fit Kubernetes scaling and shrink public port ranges. The relay locates the instance owning a session using routing information embedded in the ICE ufrag, then forwards via cache; global entry points and nearest-signaling routing shorten connection paths while preserving standard client protocol behavior. OpenAI also describes port reuse, thread pinning, and low-allocation optimizations in the Go implementation.

## Practical use

Provides an architecture reference for one-to-one real-time audio services, especially for understanding the constraints among first-packet routing, session ownership, global access, and containerized deployment.

## Evidence and limitations

The design targets one-to-one, latency-sensitive traffic; multi-party calls may still suit an SFU. The article gives no specific latency reduction figures, and the relay retains short-term mappings and caches, so it is not fully stateless.

[Source](https://openai.com/index/delivering-low-latency-voice-ai-at-scale)
