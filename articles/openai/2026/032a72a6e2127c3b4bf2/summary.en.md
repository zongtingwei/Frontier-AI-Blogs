---
article_id: 032a72a6e2127c3b4bf2
source_content_hash: 41bd4002bbe61a4490f6d52830b3c648ca835165022093b8004ec4f0a7064532
source_summary_hash: 73ade225ed69b3c6e46cfcf618a66fc78f609f1afbf44a8d5e13c72e8c0d4dcc
generated_at: '2026-11-13T10:47:39+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The team used Codex from the very beginning of the project to the very
  end
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:45+00:00'
  input_hash: 592c34ddb12beaed493892ed150b32bb4846f47a6aaccf3e313be1f516ddc0e9
---

# How Wasmer used Codex to build a Node.js runtime for the edge

This case study describes Wasmer using Codex to develop Edge.js, letting Node.js workloads run in WebAssembly sandboxes, supporting JavaScript apps, MCP, and agents without Docker. Codex was involved from initial architecture through product polish and helped locate errors via logs and low-level debugging. The team reports completing the runtime in two weeks, estimating a year without Codex, and claims a 10-20x speedup.

## Practical use

Shows how a small team applied a coding agent across architecture, implementation, and low-level debugging in a complex engineering project, a useful reference for evaluating similar collaboration models.

## Evidence and limitations

The speedup is company-reported; the 'one year' figure is a counterfactual estimate without Codex, not a controlled comparison. No compatibility, performance, or security testing is provided, so full Node.js support and industry-first claims cannot be verified.

[Source](https://openai.com/index/wasmer)
