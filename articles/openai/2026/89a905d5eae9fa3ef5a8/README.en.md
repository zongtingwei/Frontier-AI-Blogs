# How iFood scales coding agents across 15,000 repositories

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-24

The blog describes iFood's Remote Agents Platform: teams submit tasks via a REST API, and the platform runs GPT-5.6 Luna remotely in an isolated sandbox, handling repository cloning, agent execution, and merge request publication, with Structured Outputs validating results against predefined contracts. The platform has executed over 25,000 tasks at an average cost of $0.04 per run. After its internal security platform migrated to it, the number and accuracy of vulnerability fixes more than doubled, covering more than 15,000 repositories.

## Practical use

Shows how to unify agent-execution infrastructure across teams behind an internal API layer, offering a reference for sandbox isolation, combining deterministic steps with agent execution, structured output validation, and per-run cost-based architecture decisions at scale.

## Evidence and limitations

Data comes from OpenAI's customer story page and iFood's own account (e.g., doubled fix accuracy), so it is company-reported and not independently verified; the 'GPT-5.6 Luna' model name and performance trade-off judgments reflect the blog's statement at the time, and costs and results are specific to iFood's context, so applicability varies by organization.

[Source](https://openai.com/business/customer-stories/ifood)
