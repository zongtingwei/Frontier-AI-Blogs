---
article_id: 86ce8697fdda4d3b67da
source_content_hash: e336adee7ee29696eeff807ee961958942d377753ca5260a03571e8fc2c0244f
source_summary_hash: 1152edd17019d4842d8d01d04385d05bd8a158639e9cf1d49e67e0e13d6582e3
generated_at: '2026-12-12T02:41:38+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Claude combines related tool calls into one piece of JavaScript, which
  suits jobs that need
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-12T02:41:38+00:00'
  input_hash: a3ed022935a69a3c626f71930a7021e984b249eaa2f0e75583d68abaebc3acab
---

# Code Mode Supports Multiple Cloud Providers

The blog explains that Claude Code users on Amazon Bedrock, Google Cloud's Agent Platform, Microsoft Foundry, or Claude Platform on AWS could enable Code Mode in terminal sessions. It combines related tool calls into one piece of JavaScript for jobs such as repeated cross-file edits; users needed version 2.1.331 or later, had to check requirements, and launch with the specified environment variable.

## Practical use

It provides a batching approach for tool calls in cloud-deployed Claude Code, reducing fragmented calls during repetitive multi-file operations.

## Evidence and limitations

It was experimental, off by default, and required explicit activation. It covered only the listed cloud access routes and required the stated version and other operating conditions.

[Source](https://claude.com/changelog/code-mode-on-cloud-providers)
