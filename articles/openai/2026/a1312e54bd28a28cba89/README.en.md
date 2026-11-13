# Helping ChatGPT better recognize context in sensitive conversations

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-14

This safety update targets risks of suicide, self-harm, and harm to others, training the model to recognize gradually emerging cues and using short-retention, purpose-restricted factual safety summaries to bridge separate conversations. OpenAI reported that in internal evaluations simulating high-risk scenarios, intended safe responses in long single conversations improved by 50% and 16% respectively, with improvements in cross-conversation evaluations as well. The summaries are not used for general personalization or long-term memory; the goal is to refuse dangerous details, de-escalate, or direct to support when needed.

## Practical use

Helps readers understand the design of safety context across turns and sessions, and the constraints on safety summaries in purpose, retention time, and factuality.

## Evidence and limitations

Results measure intended safe responses in internal simulated scenarios, not real-world harm reduction or clinical efficacy; full baselines, false-positive rates, and specific retention periods are not given.

[Source](https://openai.com/index/chatgpt-recognize-context-in-sensitive-conversations)
