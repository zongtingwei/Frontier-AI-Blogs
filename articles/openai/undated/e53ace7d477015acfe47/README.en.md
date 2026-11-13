# OpenAI CUA Evaluation: Supplementary Information on Computer-Using Agents

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/5e363a2c8df92e785865700e4056fab88d36aba3f0fea19e4d331bd7b47e0b89.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

This January 2025 OpenAI supplement documents CUA (Computer Using Agent) evaluation environments, prompts, sampling, and scoring: WebArena and WebVoyager run in the Operator browser rather than a Playwright browser because the model navigates through a visual action space without navigation-controlling tool calls, while OSWorld uses the authors' VMware Ubuntu virtual machine with the dock moved to the right for a small performance improvement. WebArena receives website-specific prompts with operating tips and a required Answer:<answer> format, returning N/A for infeasible tasks; OSWorld uses general prompts identifying disabled tools, supplying account passwords, and encouraging copy-and-paste, while WebVoyager uses benchmark questions without additional information. Default sampling is pass@1 autoregressive generation at temperature 0.6 with a maximum of 200 steps, and WebVoyager uses gpt-4o grading after removing 35 invalid tasks because live website content had changed.

## Practical use

Provides settings for reproducing or comparing visual CUA-style agents on WebArena, OSWorld, and WebVoyager. It clarifies how website tips, answer-format requirements, sampling parameters, grading protocols, and changes to live websites can affect benchmark results.

## Evidence and limitations

The report describes evaluation methods without numerical model-performance results, and WebVoyager's changing live websites and removal of 35 invalid tasks prevent direct comparisons across evaluation dates. Results depend on specific settings, including dock placement, disabled computer tools, supplied passwords, and prompts, and may change under other configurations.

[Source](https://cdn.openai.com/cua/CUA_eval_extra_information.pdf)
