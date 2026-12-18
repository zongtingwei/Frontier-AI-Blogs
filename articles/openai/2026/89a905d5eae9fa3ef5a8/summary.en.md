---
article_id: 89a905d5eae9fa3ef5a8
source_content_hash: c14f76b2381e48b309add6b5172fcd924c04ab9b61454fca92aeda7de082f510
source_summary_hash: c741c66444a80e2942e78ef341048c7af8bc5ecdada63dfef6939b7b0b3cba7e
generated_at: '2026-12-18T01:58:18+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'The Remote Agents Platform turned engineering tasks into API calls:
  teams delegate the work'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:54+00:00'
  input_hash: 7e902a03290b3f474868d7349588d92369d7be2836cb4a2c4364dff8c5c06efc
---

# How iFood scales coding agents across 15,000 repositories

iFood built an internal Remote Agents Platform on OpenAI's GPT-5.6 Luna model, delegating coding tasks via REST API to isolated sandboxed environments that return results as merge requests. The platform has completed over 25,000 tasks at an average cost of $0.04 per run, covering more than 15,000 repositories. Workflows alternate deterministic steps (cloning repos, publishing results) with in-sandbox agent execution, and Structured Outputs constrain results so task success can be judged automatically; the internal security product connected to the platform more than doubled both vulnerability fix counts and accuracy.

## Practical use

Offers an architectural reference for deploying automated coding tasks across large codebases: designing an internal agent runtime, combining deterministic steps with agent execution, validating results with structured outputs, and treating per-run cost as an architectural input. The Lessons and Tips sections provide directly reusable practices, such as exposing agent capabilities via internal APIs, isolating each run in its own sandbox, and starting with high-pain internal users (here, the security platform).

## Evidence and limitations

The figures are iFood's self-reported internal metrics (task counts, cost, fix accuracy gains), presented unilaterally in an official customer story without independent verification. The "doubled" vulnerability-fixing claim is a before-and-after comparison within its internal security platform, not a general benchmark of model capability; GPT-5.6 Luna was the model version at the time of the blog post.

[Source](https://openai.com/business/customer-stories/ifood)
