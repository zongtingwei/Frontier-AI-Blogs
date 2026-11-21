# Time awareness and async input for personal agents

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-20

The blog covers two OpenAI Agents API features: time awareness, which periodically reminds the model of the current time so it can adjust research depth and writing pace to deadlines, and async function tools like request_user_input_async, which let an agent continue retrieval work while waiting for a user's clarifying answer. Using the example of preparing a client briefing 15 minutes before a meeting, it walks through a complete code flow: creating an agent, handling async questions and replies, returning no_answer at the cutoff, and attaching the current time before each request when hand-writing the loop with the Responses API.

## Practical use

Developers can follow the full example code to build deadline-driven workflows for personal agents: configure experimental.time_awareness and the web_search tool, handle async questions via the event stream, return no_answer when the user doesn't respond by the cutoff, and deliver whatever results exist as a fallback.

## Evidence and limitations

The features rely on the Agents API and gpt-6.2-astra model configuration described at the time of the blog (e.g., experimental.time_awareness) and are experimental interfaces whose shape and parameters may change across versions. The example requires converting relative times to absolute timestamps and depends on an application-layer timer for the fallback delivery.

[Source](https://developers.openai.com/blog/time-awareness-and-async-input-for-personal-agents)
