---
article_id: d7726fc963b246408ee1
source_content_hash: 801e44d7defedda6f36fe153ce6c68dde98cc7cc6ce1e7d9ae53071bfbd00001
source_summary_hash: 3f1b8fc24a8f4d490d03002461f6df325b39f8b8223406794184984595d04a01
generated_at: '2026-11-13T10:39:48+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we needed to isolate trusted deterministic logic from un-trusted LLM
  execution
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:10+00:00'
  input_hash: ddb0e477f727b5d7fd88b683422493a97c067f5afa98ed2b018d032c96d996fd
---

# Securing persistent agents like OpenClaw at OpenAI

The article describes OpenAI's security architecture for internally deploying persistent agents: it separates a trusted gateway from the untrusted agent execution environment, with network allowlists, file and process isolation, and credential proxying establishing hard boundaries. The company also states it enforces automated review of all agent actions, assigns agents distinct identities, and logs their full activity; at the time, OpenAI had more than 500 backend agents actively running, and OpenClaw Enterprise remained in a pilot phase.

## Practical use

It can serve as a reference for enterprises designing long-running autonomous agents, particularly for working through control-plane isolation, credential protection, permission constraints, identity auditing, and log access controls.

## Evidence and limitations

The content is internal deployment experience and a configuration example, without security attack test results or quantified productivity assessments. Model-based review is not a security guarantee, and the example allowlists and paths need to be adapted to actual workloads.

[Source](https://developers.openai.com/blog/securing-persistent-agents-like-openclaw-at-openai)
