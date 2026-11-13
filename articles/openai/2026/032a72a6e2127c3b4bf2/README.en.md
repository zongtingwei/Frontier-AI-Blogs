# How Wasmer used Codex to build a Node.js runtime for the edge

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-03

This case study describes Wasmer using Codex to develop Edge.js, letting Node.js workloads run in WebAssembly sandboxes, supporting JavaScript apps, MCP, and agents without Docker. Codex was involved from initial architecture through product polish and helped locate errors via logs and low-level debugging. The team reports completing the runtime in two weeks, estimating a year without Codex, and claims a 10-20x speedup.

## Practical use

Shows how a small team applied a coding agent across architecture, implementation, and low-level debugging in a complex engineering project, a useful reference for evaluating similar collaboration models.

## Evidence and limitations

The speedup is company-reported; the 'one year' figure is a counterfactual estimate without Codex, not a controlled comparison. No compatibility, performance, or security testing is provided, so full Node.js support and industry-first claims cannot be verified.

[Source](https://openai.com/index/wasmer)
