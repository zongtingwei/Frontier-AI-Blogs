# Introducing CodeMender: an AI agent for code security

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-10-06

This blog introduces CodeMender, an AI agent built on Gemini Deep Think models that automatically pinpoints vulnerability root causes and generates security patches. Over the past six months it has upstreamed 72 security fixes to open source projects, including some as large as 4.5 million lines of code; the agent uses static/dynamic analysis, fuzzing, and SMT solvers, plus an LLM-based critique tool to verify patches cause no regressions. Examples include fixing an XML-parsing stack-management root cause and proactively rewriting libwebp with -fbounds-safety annotations to eliminate buffer overflow vulnerability classes.

## Practical use

Demonstrates how AI agents can handle both reactive patching and proactive code rewriting for security, showing concrete workflows for root-cause localization, automatic correction of errors and test failures, and functional-equivalence validation—useful reference for building automated code security tools.

## Evidence and limitations

These are early research results; currently all patches are reviewed by human researchers before being submitted upstream. The count of 72 fixes and their effectiveness are officially self-reported, and gradual expansion to all developers has not yet happened.

[Source](https://deepmind.google/blog/introducing-codemender-an-ai-agent-for-code-security)
