# March 20 ChatGPT Outage: What Happened and How It Was Fixed

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-03-24

OpenAI's official postmortem attributes the incident to a redis-py bug in which, after an asynchronous request is cancelled, leftover responses on a connection could be returned to other requests. This caused some users to see other users' chat titles, and in specific cases the first message of a new conversation. The investigation found the same defect could have exposed some payment information of roughly 1.2% of Plus subscribers active during a particular nine-hour window, though full card numbers were not leaked; the bug (in the Asyncio redis-py client for Redis Cluster) has been fixed, with added user-matching validation, logging, and cluster robustness improvements.

## Practical use

A concrete case study for async connection pools, cache isolation, and incident response, showing how request cancellation can escalate into cross-user data exposure.

## Evidence and limitations

The 1.2% figure refers to potential exposure among Plus subscribers active in a specific window, not all users or a confirmed breach rate; the investigation and remediation conclusions are company-reported.

[Source](https://openai.com/index/march-20-chatgpt-outage)
