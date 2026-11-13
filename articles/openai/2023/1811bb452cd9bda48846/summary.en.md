---
article_id: 1811bb452cd9bda48846
source_content_hash: a7c067c20c1c6929355ed117bf8ac08579ee33780750421d280f8e927a38cc9d
source_summary_hash: 2f18609c0e0d1905da07dc31613f81a9b6c541c521cbe3ed01239fbc4c2121e7
generated_at: '2026-11-13T10:56:34+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: This bug only appeared in the Asyncio redis-py client for Redis Cluster,
  and has now been fixed.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:11+00:00'
  input_hash: 15db344ff0dfacd62299298d9d3554c585659be8165d835a8c22a401428d2b5d
---

# March 20 ChatGPT Outage: What Happened and How It Was Fixed

OpenAI's official postmortem attributes the incident to a redis-py bug in which, after an asynchronous request is cancelled, leftover responses on a connection could be returned to other requests. This caused some users to see other users' chat titles, and in specific cases the first message of a new conversation. The investigation found the same defect could have exposed some payment information of roughly 1.2% of Plus subscribers active during a particular nine-hour window, though full card numbers were not leaked; the bug (in the Asyncio redis-py client for Redis Cluster) has been fixed, with added user-matching validation, logging, and cluster robustness improvements.

## Practical use

A concrete case study for async connection pools, cache isolation, and incident response, showing how request cancellation can escalate into cross-user data exposure.

## Evidence and limitations

The 1.2% figure refers to potential exposure among Plus subscribers active in a specific window, not all users or a confirmed breach rate; the investigation and remediation conclusions are company-reported.

[Source](https://openai.com/index/march-20-chatgpt-outage)
