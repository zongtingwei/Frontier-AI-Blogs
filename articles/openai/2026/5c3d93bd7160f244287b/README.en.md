# How OpenAI delivers low-latency voice AI at scale

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-04

OpenAI rebuilt its WebRTC infrastructure for real-time voice, separating a lightweight UDP relay from transceivers that hold full protocol state, to fit Kubernetes scaling and shrink public port ranges. The relay locates the instance owning a session using routing information embedded in the ICE ufrag, then forwards via cache; global entry points and nearest-signaling routing shorten connection paths while preserving standard client protocol behavior. OpenAI also describes port reuse, thread pinning, and low-allocation optimizations in the Go implementation.

## Practical use

Provides an architecture reference for one-to-one real-time audio services, especially for understanding the constraints among first-packet routing, session ownership, global access, and containerized deployment.

## Evidence and limitations

The design targets one-to-one, latency-sensitive traffic; multi-party calls may still suit an SFU. The article gives no specific latency reduction figures, and the relay retains short-term mappings and caches, so it is not fully stateless.

[Source](https://openai.com/index/delivering-low-latency-voice-ai-at-scale)
