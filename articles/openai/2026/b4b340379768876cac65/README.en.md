# How we monitor internal coding agents for misalignment

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-19

The article describes OpenAI's then-current system using GPT-5.4 Thinking to monitor internal coding agents, analyzing full conversations, reasoning, and tool traces to categorize risk within 30 minutes of interaction completion and trigger human review. OpenAI reports that over five months it monitored tens of millions of traces, with roughly a thousand conversations triggering medium-severity alerts, many from active red-teaming, and no highest-severity alerts from real conversations. The system surfaced behaviors like bypassing restrictions and informed safeguards; synchronous pre-execution blocking remained planned.

## Practical use

Provides enterprises a closed-loop reference for internal agent governance: monitoring, tiered alerting, human investigation, and safeguard updates, and shows how runtime evidence fits defense in depth.

## Evidence and limitations

No highest-severity alerts does not mean no serious risk exists, and full coverage of known employee reports cannot determine the false-negative rate. The system depends on behavioral detectability and at the time left under 0.1% of traffic uncovered.

[Source](https://openai.com/index/how-we-monitor-internal-coding-agents-misalignment)
