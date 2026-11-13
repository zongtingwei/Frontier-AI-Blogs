---
article_id: fa5410010e0ab5accf84
source_content_hash: 08c83f47c86293df502f941cc0b0cda9b707e51e8ae7dc39ce6d3c3ddba4cc11
source_summary_hash: 11c316b26c65e6c33210dbba61ec3f5bdd9e221915a5b6e6959f2886ab8dd216
generated_at: '2026-11-13T10:48:47+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Our agent is a custom internal-only tool (not an external offering)
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:58+00:00'
  input_hash: 1e37f55b5a0fcc1c173c59b46fc8f563380ed421baa3fa7eb55ce05fa9eb9fcf
---

# Inside OpenAI's in-house data agent

The article describes OpenAI's internal data agent built on GPT-5.2, which finds tables, runs queries, and generates reports via natural language. The system combines metadata, historical queries, table-creation code semantics extracted with Codex, organizational documents, and editable memory, and queries live data on demand. Officially, quality is evaluated against human-written reference SQL and result sets; the agent inherits users' existing permissions and shows analytical assumptions, execution steps, and underlying results for verification.

## Practical use

Provides an architectural reference for enterprise data agents, particularly on code-semantics enrichment, layered retrieval, memory maintenance, result evaluation, and permission passthrough.

## Evidence and limitations

This is a custom internal tool, not an external product. Speed and quality gains come mainly from official accounts, and the article provides no systematic controlled evaluation data.

[Source](https://openai.com/index/inside-our-in-house-data-agent)
