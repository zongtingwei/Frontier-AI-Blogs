# Intuit and OpenAI build NightFalcon to secure complex workflows

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-03

Intuit and OpenAI jointly built NightFalcon, an AI security review system built on OpenAI models provided by Daybreak Red and Daybreak Blue. It first maps an application's services, data, and workflows via a code graph, with teams supplying policies and authorization rules as review context; agents then trace business workflows to find authorization gaps, excessive permissions, and missing authentication, and high-severity findings undergo adversarial review by an independent agent. Intuit reports 87% of its findings were confirmed vulnerabilities that were fixed, most commonly authorization gaps (~30%), excessive permissions (~20%), and missing authentication (~1/7).

## Practical use

Security teams can reference the workflow design (code graph, policy context, adversarial review) to find authorization-type vulnerabilities in complex business workflows spanning services and codebases; NightFalcon is open sourced, so other teams can build on the method and contribute workflow examples, feedback, and code improvements.

## Evidence and limitations

The 87% fix rate and finding-type breakdown are Intuit self-reported figures, not independent evaluations. The system targets authorization, permission, and authentication vulnerabilities that depend on business context, does not cover all vulnerability types, and was validated in Intuit's environment, so results may differ for teams reusing it.

[Source](https://openai.com/business/customer-stories/intuit)
