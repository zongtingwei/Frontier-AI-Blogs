---
article_id: 89a905d5eae9fa3ef5a8
source_content_hash: dd561ce83f002b678dd035d7a032604f3ac77a93e29efd6a81a5249c8e6ebaed
source_summary_hash: 24018442e78c3610ff257cf498f16840c97a5747052e0367d01e5856b98ab658
generated_at: '2026-11-25T00:47:28+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the number of vulnerabilities fixed more than doubled
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-25T00:48:19+00:00'
  input_hash: 54dde8b97b05463a9611878d9c0dc4c389dacd684a98d3b5021d3f954113c5e7
---

# How iFood scales coding agents across 15,000 repositories

The blog describes iFood's Remote Agents Platform: teams submit tasks via a REST API, and the platform runs GPT-5.6 Luna remotely in an isolated sandbox, handling repository cloning, agent execution, and merge request publication, with Structured Outputs validating results against predefined contracts. The platform has executed over 25,000 tasks at an average cost of $0.04 per run. After its internal security platform migrated to it, the number and accuracy of vulnerability fixes more than doubled, covering more than 15,000 repositories.

## Practical use

Shows how to unify agent-execution infrastructure across teams behind an internal API layer, offering a reference for sandbox isolation, combining deterministic steps with agent execution, structured output validation, and per-run cost-based architecture decisions at scale.

## Evidence and limitations

Data comes from OpenAI's customer story page and iFood's own account (e.g., doubled fix accuracy), so it is company-reported and not independently verified; the 'GPT-5.6 Luna' model name and performance trade-off judgments reflect the blog's statement at the time, and costs and results are specific to iFood's context, so applicability varies by organization.

[Source](https://openai.com/business/customer-stories/ifood)
