---
article_id: e53ace7d477015acfe47
source_content_hash: d87be88164d1e9ff3a7c9def78202f03beb9c3a42c75cd9e011344edbdf41fd5
source_summary_hash: 305cf79b75ff18c64c2647f9aeb4869b646db7c9b1106d404bf1a71c8312e2ad
generated_at: '2026-11-13T15:29:39+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: All results are obtained by pass@1 autoregressive sampling
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:13+00:00'
  input_hash: ee78e550c060cc1adec6e84b1ba285b15802191ee4dd4f13a7dcf45788fa3e0c
---

# OpenAI CUA Evaluation: Supplementary Information on Computer-Using Agents

This January 2025 OpenAI supplement documents CUA (Computer Using Agent) evaluation environments, prompts, sampling, and scoring: WebArena and WebVoyager run in the Operator browser rather than a Playwright browser because the model navigates through a visual action space without navigation-controlling tool calls, while OSWorld uses the authors' VMware Ubuntu virtual machine with the dock moved to the right for a small performance improvement. WebArena receives website-specific prompts with operating tips and a required Answer:<answer> format, returning N/A for infeasible tasks; OSWorld uses general prompts identifying disabled tools, supplying account passwords, and encouraging copy-and-paste, while WebVoyager uses benchmark questions without additional information. Default sampling is pass@1 autoregressive generation at temperature 0.6 with a maximum of 200 steps, and WebVoyager uses gpt-4o grading after removing 35 invalid tasks because live website content had changed.

## Practical use

Provides settings for reproducing or comparing visual CUA-style agents on WebArena, OSWorld, and WebVoyager. It clarifies how website tips, answer-format requirements, sampling parameters, grading protocols, and changes to live websites can affect benchmark results.

## Evidence and limitations

The report describes evaluation methods without numerical model-performance results, and WebVoyager's changing live websites and removal of 35 invalid tasks prevent direct comparisons across evaluation dates. Results depend on specific settings, including dock placement, disabled computer tools, supplied passwords, and prompts, and may change under other configurations.

[Source](https://cdn.openai.com/cua/CUA_eval_extra_information.pdf)
