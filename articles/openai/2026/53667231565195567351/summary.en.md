---
article_id: '53667231565195567351'
source_content_hash: dad4f5115422866ec28993fbf25c7b4cbd46714bb8fb9e9fc2aa696db2a8310c
source_summary_hash: 5e4cee727259534fe1366b66625fe54c4c510f3a4c528a8f38c869f639173ee4
generated_at: '2026-11-21T03:17:09+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: gives the model periodic reminders of the current time so it can adjust
  its work to the deadline
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-21T03:18:09+00:00'
  input_hash: 74d02f9349b23d04c8dd7912cca106959517e0d0d00fb6d21e627df16657f29c
---

# Time awareness and async input for personal agents

The blog covers two OpenAI Agents API features: time awareness, which periodically reminds the model of the current time so it can adjust research depth and writing pace to deadlines, and async function tools like request_user_input_async, which let an agent continue retrieval work while waiting for a user's clarifying answer. Using the example of preparing a client briefing 15 minutes before a meeting, it walks through a complete code flow: creating an agent, handling async questions and replies, returning no_answer at the cutoff, and attaching the current time before each request when hand-writing the loop with the Responses API.

## Practical use

Developers can follow the full example code to build deadline-driven workflows for personal agents: configure experimental.time_awareness and the web_search tool, handle async questions via the event stream, return no_answer when the user doesn't respond by the cutoff, and deliver whatever results exist as a fallback.

## Evidence and limitations

The features rely on the Agents API and gpt-6.2-astra model configuration described at the time of the blog (e.g., experimental.time_awareness) and are experimental interfaces whose shape and parameters may change across versions. The example requires converting relative times to absolute timestamps and depends on an application-layer timer for the fallback delivery.

[Source](https://developers.openai.com/blog/time-awareness-and-async-input-for-personal-agents)
