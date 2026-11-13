# Rapidly scaling online storage to serve over 1 billion ChatGPT users

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-11

The article recounts how Habitat evolved from a Python client library into a standalone storage service to centralize deployment, permissions and observability, using event-loop monitoring, connection-reuse adjustments and Envoy to mitigate tail latency and connection pressure. Its constrained NoSQL API makes request costs more predictable, with complex queries offloaded via CDC to Rockset. OpenAI says two engineers completed a Rust rewrite in Q2 2026 using Codex and GPT-5.5, improving CPU and memory efficiency 6x and 15x respectively.

## Practical use

An actionable high-throughput service troubleshooting case covering asyncio scheduling delays, LIFO connection-reuse feedback loops, and isolation of online storage from complex queries.

## Evidence and limitations

Scale and performance figures come from internal reports without full benchmark methodology. The Python service's peak of over 20 million requests per second and platform total of over 70 million use different measures, and the gains cannot be directly extrapolated to other systems.

[Source](https://openai.com/index/scaling-storage-one-billion-users-part-one)
