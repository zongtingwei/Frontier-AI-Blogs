# A postmortem of three recent issues

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-09-17

Anthropic's official postmortem of three intermittent infrastructure bugs from August to early September that degraded Claude's response quality. First, from August 5, some Sonnet 4 requests were misrouted to 1M-token-context servers, affecting 16% of Sonnet 4 requests at the August 31 peak. Second, an August 25 TPU deployment configuration error corrupted outputs (occasional Thai or Chinese characters in English responses); third, an XLA:TPU compiler bug in approximate top-k, confirmed to affect Haiku 3.5. Anthropic states it never reduces model quality due to demand, time of day, or server load, and explains when each bug was fixed (e.g., the routing fix deployed September 4) and why detection was difficult.

## Practical use

Offers real-world failure cases in routing, sampling, and compiler layers when serving models at scale across AWS Trainium, NVIDIA GPUs, and Google TPUs, plus technical detail on XLA precision mismatch and approximate top-k—useful for operations design, evaluation infrastructure, and debugging.

## Evidence and limitations

This is an official retrospective; timelines, impact percentages, and affected-model scope are Anthropic self-reported. The compiler bug was not reproduced on Sonnet 4 or Opus 3 (rollback was preventive), impact varied considerably across platforms (Amazon Bedrock, Vertex AI), and it describes historical events, not the current state.

[Source](https://www.anthropic.com/research/a-postmortem-of-three-recent-issues)
