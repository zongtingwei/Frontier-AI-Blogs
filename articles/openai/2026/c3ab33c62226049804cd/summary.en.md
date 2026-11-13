---
article_id: c3ab33c62226049804cd
source_content_hash: b2271789f35cb350164546c28942f7d756323a46c0c68f77246499cf55b34ea8
source_summary_hash: d5a4fa9f03ea4347e83bffbe1e3541d365203eb2a7ef41763f15f8ec2bd752b7
generated_at: '2026-11-13T10:47:42+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: memories are automatically updated as time passes, allowing ChatGPT
  to revise its memory
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:59+00:00'
  input_hash: 3914c33c240ce7cc67067664cc6a182b879c7f530620cfc23917eb8fdba3c491
---

# Dreaming: Better memory for a more helpful ChatGPT

The article introduces the Dreaming-based memory architecture, which updates user context, preferences, and time-sensitive information by synthesizing past conversations in the background, with memory summaries letting users view and correct memories. Officially reported evaluations show improvements in factual recall, preference adherence, and updating over time, with roughly fivefold lower serving compute demand for free users. The rollout initially targeted US Plus and Pro users, with plans to expand regions and tiers.

## Practical use

Helps readers understand how long-term conversational memory handles stale information and preference continuity, and offers a reference for designing memory evaluations and user correction interfaces.

## Evidence and limitations

The text does not show evaluation sample sizes, specific scores, or how compute costs were measured. Examples are illustrative scenarios, and the rollout plan at publication time does not reflect current availability.

[Source](https://openai.com/index/chatgpt-memory-dreaming)
