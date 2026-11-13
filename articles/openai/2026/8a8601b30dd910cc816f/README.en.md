# Why Codex Security Doesn't Include a SAST Report

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-16

The article explains why Codex Security starts from repository architecture, trust boundaries, and intended behavior rather than ingesting static application security testing (SAST) reports first. The core question is whether validation or sanitization steps remain safe after downstream decoding, normalization, and parsing, not merely whether data flows pass through a check. It describes combining repository context, minimal code snippets, micro-fuzzing, constraint solving, and sandbox verification to strengthen evidence for findings, and discusses how static reports can bias the search.

## Practical use

Offers actionable guidance for security review: formulate testable hypotheses around conditions a system must maintain, examine transformation chains and state logic, and use reproduction evidence to reduce manual triage burden.

## Evidence and limitations

This is a design rationale and methodology description with no recall, false-positive rates, or quantitative comparisons against SAST. Sandbox verification presupposes executable conditions, and the article still acknowledges SAST's role in defense in depth.

[Source](https://openai.com/index/why-codex-security-doesnt-include-sast)
