---
article_id: d5586bff1aad9fb6a4c5
source_content_hash: f8df8dd30d69fd4ec0cdd16602d4a473e4ba91f390c714c5dbd68f7468c78814
source_summary_hash: 3acd6e255b8f9e3251357ed356dd827c7e09ca2d26009dd370b6a875c1be36ac
generated_at: '2026-12-18T01:58:15+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: completed the role-based access-control overhaul in two days
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:55+00:00'
  input_hash: 65c3c6d331bb7c7e101b9d843e353d1f11e6f857fc1d99470f4aba53e3cacac8
---

# Sierra completes 3 months of work in 2 days with Codex

Sierra built an internal AI platform, Pinecone, using Codex, connecting the Codex app server to an agent harness and running an end-to-end cloud agent within a week; within three months of launch, over 90% of employees were using it. Engineer Allen Chen used Codex for a role-based access control overhaul: first generating an architecture diagram and a several-hundred-step plan, then producing pull requests in parallel with sub-agents, and finally having an orchestrator verify them in a development environment using browser tools. He estimates the work would have taken about a quarter without Codex but was completed in two days, covering 80 permissions, over 100 pull requests, and 50,000 lines of code.

## Practical use

Shows how enterprises can reuse Codex's agent harness and app server to build internal platforms, and how planning, parallel sub-agents, and browser-based verification can accelerate large refactors.

## Evidence and limitations

The data comes from self-reported Sierra/OpenAI customer story materials; the time estimate (two days versus three months) is the participant's own estimate, not an independent measurement, and results depend on their specific engineering environment, so they may not reproduce in other teams.

[Source](https://openai.com/business/customer-stories/sierra-internal-ai-codex)
