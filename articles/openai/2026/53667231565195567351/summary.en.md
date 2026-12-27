---
article_id: '53667231565195567351'
source_content_hash: c1844348a5a0c95885795ed5f5f22c58db90dd788953f79e5dc7c775bfbb85eb
source_summary_hash: 863e824bdb612746154ff1a1d1f448d7bfd804254638922f18de9d8e939aa143
generated_at: '2026-12-27T04:41:02+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: gives the model periodic reminders of the current time so it can adjust
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-27T04:41:47+00:00'
  input_hash: 9b3136afaa34919b9862a1a74183393c11fa4c009b233412f54e631292eef386
---

# Time awareness and async input for personal agents

The blog introduces the Agents API's new time awareness feature (experimental.time_awareness) and async function tools, demonstrating a full pre-meeting briefing workflow: researching a client company within 15 minutes, using the request_user_input_async tool to continue searching while awaiting user clarification of the meeting's purpose, and delivering the briefing by the deadline. It walks through code steps for creating an agent, starting a session with a deadline, handling questions in the event stream, returning answered or no_answer tool results, and retrieving the final_answer, plus an alternative hand-written Responses API loop that appends the current time as a developer message before each request and uses an application timer to force delivery.

## Practical use

Provides directly reusable configuration and code patterns for building personal agents with deadlines: setting time awareness, enabling live-mode web_search, defining an async question tool, converting phrases like 'in 15 minutes' to absolute timestamps, handling fallback delivery when no one answers, and recovery and cleanup after stream disconnection.

## Evidence and limitations

Based on the Agents API and Responses API interface documentation at publication time; fields such as experimental.time_awareness were experimental then. The example uses the gpt-6.3-astra model and requires a project API key with Agents API access; the article is a demo scenario, not product claims or benchmark results.

[Source](https://developers.openai.com/blog/time-awareness-and-async-input-for-personal-agents)
