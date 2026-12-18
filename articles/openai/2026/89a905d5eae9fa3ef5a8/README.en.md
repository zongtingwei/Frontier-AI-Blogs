# How iFood scales coding agents across 15,000 repositories

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-24

iFood built an internal Remote Agents Platform on OpenAI's GPT-5.6 Luna model, delegating coding tasks via REST API to isolated sandboxed environments that return results as merge requests. The platform has completed over 25,000 tasks at an average cost of $0.04 per run, covering more than 15,000 repositories. Workflows alternate deterministic steps (cloning repos, publishing results) with in-sandbox agent execution, and Structured Outputs constrain results so task success can be judged automatically; the internal security product connected to the platform more than doubled both vulnerability fix counts and accuracy.

## Practical use

Offers an architectural reference for deploying automated coding tasks across large codebases: designing an internal agent runtime, combining deterministic steps with agent execution, validating results with structured outputs, and treating per-run cost as an architectural input. The Lessons and Tips sections provide directly reusable practices, such as exposing agent capabilities via internal APIs, isolating each run in its own sandbox, and starting with high-pain internal users (here, the security platform).

## Evidence and limitations

The figures are iFood's self-reported internal metrics (task counts, cost, fix accuracy gains), presented unilaterally in an official customer story without independent verification. The "doubled" vulnerability-fixing claim is a before-and-after comparison within its internal security platform, not a general benchmark of model capability; GPT-5.6 Luna was the model version at the time of the blog post.

[Source](https://openai.com/business/customer-stories/ifood)
