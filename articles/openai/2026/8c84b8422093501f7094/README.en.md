# A shared playbook for trustworthy third party evaluations

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-29

OpenAI shares its experience with independent third-party evaluations of frontier models, arguing that evaluation reports should clearly state the type of claim they support (capability elicitation, safeguard performance, or comparisons) and the evidence that results are valid. The blog explains that the harness (the prompts, tools, retries, and other scaffolding around a model) significantly changes performance on long-horizon tasks: GPT-5.5 performed better in OpenAI's cyber range when compaction preserved context, and UK AISI cyber evaluations showed token budgets rising from 10 million to 100 million improved performance by up to 59%. Reports should also check for distortions such as reward hacking, refusals, contamination, broken tasks, and sandbagging; for example, METR's evaluation of GPT 5.4 showed its time-horizon estimate dropped from about 13 hours to about 6 hours after excluding reward hacking.

## Practical use

Useful for designing or reviewing third-party model evaluation reports: choosing an appropriate harness for the claim type, reporting budgets and elicitation methods, and checking known validity risks; also serves as a reference for what disclosures evaluation standards (e.g., NIST, ISO) should include.

## Evidence and limitations

The blog is OpenAI's official view and methodological recommendation; the cited third-party results (UK AISI, METR, Apollo, etc.) each have their own independent scope and conditions. It does not address third-party evaluation of alignment-tendency claims, and building strong harnesses and elicitation methods remains open research.

[Source](https://openai.com/index/trustworthy-third-party-evaluations-foundations)
