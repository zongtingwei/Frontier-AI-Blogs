# Time awareness and async input for personal agents

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-20

The blog introduces the Agents API's new time awareness feature (experimental.time_awareness) and async function tools, demonstrating a full pre-meeting briefing workflow: researching a client company within 15 minutes, using the request_user_input_async tool to continue searching while awaiting user clarification of the meeting's purpose, and delivering the briefing by the deadline. It walks through code steps for creating an agent, starting a session with a deadline, handling questions in the event stream, returning answered or no_answer tool results, and retrieving the final_answer, plus an alternative hand-written Responses API loop that appends the current time as a developer message before each request and uses an application timer to force delivery.

## Practical use

Provides directly reusable configuration and code patterns for building personal agents with deadlines: setting time awareness, enabling live-mode web_search, defining an async question tool, converting phrases like 'in 15 minutes' to absolute timestamps, handling fallback delivery when no one answers, and recovery and cleanup after stream disconnection.

## Evidence and limitations

Based on the Agents API and Responses API interface documentation at publication time; fields such as experimental.time_awareness were experimental then. The example uses the gpt-6.3-astra model and requires a project API key with Agents API access; the article is a demo scenario, not product claims or benchmark results.

[Source](https://developers.openai.com/blog/time-awareness-and-async-input-for-personal-agents)
