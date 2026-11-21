# Google Labs Introduces Stitch Loop: A Long-Running Agent for Continuous Product Improvement

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-18

Google Labs announced Stitch Loop, a long-running agent that connects a codebase and live metrics to continuously find and fix issues after a product ships. It ingests product context via 180+ integrations, custom MCP servers, or local uploads, and works in a four-step loop of suggestions, plans, builds, and retrospectives, writing code in a cloud sandbox and submitting GitHub PRs that require human review before merging. It ships with three default loops—security, latency, and accessibility—where the security loop combines Gemini 4 Carbon with DeepMind's CodeMender to scan for vulnerabilities, and users can create custom loops such as improving checkout conversion.

## Practical use

Readers can learn the product's workflow and integration options, use it as a service layer for coding agents or get daily insight digests via @stitch in Slack. Those interested can join a global waitlist, with Google AI Ultra users prioritized.

## Evidence and limitations

This is Google's official product announcement blog, i.e., vendor self-description with no third-party reviews or real-world performance data. Availability was limited to a waitlist at the time, so actual usability and performance remain unverified.

[Source](https://blog.google/innovation-and-ai/models-and-research/google-labs/stitch-loop)
