# Securing persistent agents like OpenClaw at OpenAI

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-12

The article describes OpenAI's security architecture for internally deploying persistent agents: it separates a trusted gateway from the untrusted agent execution environment, with network allowlists, file and process isolation, and credential proxying establishing hard boundaries. The company also states it enforces automated review of all agent actions, assigns agents distinct identities, and logs their full activity; at the time, OpenAI had more than 500 backend agents actively running, and OpenClaw Enterprise remained in a pilot phase.

## Practical use

It can serve as a reference for enterprises designing long-running autonomous agents, particularly for working through control-plane isolation, credential protection, permission constraints, identity auditing, and log access controls.

## Evidence and limitations

The content is internal deployment experience and a configuration example, without security attack test results or quantified productivity assessments. Model-based review is not a security guarantee, and the example allowlists and paths need to be adapted to actual workloads.

[Source](https://developers.openai.com/blog/securing-persistent-agents-like-openclaw-at-openai)
