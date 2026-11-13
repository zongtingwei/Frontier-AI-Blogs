---
article_id: 3784d7aba9718af9aa19
source_content_hash: 3704ff2c0551e57e798aa6a5f99e84211c27508bd969cab3279074cb82469fb3
source_summary_hash: db982d65e810066669b8a2df261267cf3bdee2783ff7aa1ccf677ea5d8e2ea94
generated_at: '2026-11-13T10:46:19+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: However, agents still require significant human steering to be successful,
  especially as task complexity rises.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:06+00:00'
  input_hash: f6c9c34cab0c1867822b9c3837794787b45999d5ece4bd129c492cbe37a99014
---

# Research acceleration: The view inside OpenAI

Based on internal usage records, OpenAI reports that coding agents are taking on more experiments, infrastructure debugging, and longer-horizon tasks, and claims a 'research intern' stage of executing well-specified research tasks under human guidance. As of mid-August of that year, agent runtime equated to 3.1 agent workdays per human workday, but over half of successfully completed 4-to-8-hour tasks still required human intervention. The article also describes a training pause and compute reallocation after a safety incident, and stresses that these activity metrics cannot be equated directly with overall research acceleration.

## Practical use

Provides a reference for measuring AI research assistance by tracking usage intensity, task success rates, human interventions, and process bottlenecks together, and monitoring how safety restrictions affect compute allocation.

## Evidence and limitations

The data are preliminary internal measurements with incomplete coverage; some task analyses excluded sessions with uncertain outcomes. Factors like compute growth changed simultaneously, so no causal link between agent use and research output can be established from this.

[Source](https://openai.com/index/research-acceleration-view-inside-openai)
