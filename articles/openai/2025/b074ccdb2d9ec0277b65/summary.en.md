---
article_id: b074ccdb2d9ec0277b65
source_content_hash: 20ce6bf83d88d693415ddc130f6a1e8497366ab31e7d2e1d4b8d24273295a84e
source_summary_hash: 620ae1d4128711afadc047e3ea65fd5d13bd5009022b3329339a5820e1476498
generated_at: '2026-12-19T06:35:21+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Pro, Plus, and Team users can activate ChatGPT’s new agentic capabilities
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:08+00:00'
  input_hash: a5262e8d4dff56fdf1c0ac7f24e7174e17cc283f40ce8f206c693b6f8ea28074
---

# Introducing ChatGPT agent: bridging research and action

OpenAI introduced ChatGPT agent, a unified agentic system combining Operator's web interaction, deep research's information synthesis, and conversational abilities. It runs tools on a virtual computer, including a visual browser, text browser, terminal, and API access, to complete end-to-end tasks. OpenAI-reported benchmarks include 41.6 pass@1 on Humanity's Last Exam (44.4 with 8 parallel rollouts), 27.4% on FrontierMath, 68.9% on BrowseComp, 45.5% on SpreadsheetBench for direct spreadsheet editing (vs 20.0% for Copilot in Excel), and clear gains over deep research and o3 on an internal investment banking modeling benchmark. The feature launches first for Pro, Plus, and Team users, with 400 messages/month for Pro and 40/month for other paid users.

## Practical use

Explains how to enable agent mode (via the tools dropdown), the available tool combinations, connector logins and browser takeover, and interaction mechanisms such as interrupting tasks, taking over the browser, and scheduled repeats; the benchmark scores serve as a reference for the model's capabilities at the time.

## Evidence and limitations

Benchmark scores are self-reported by OpenAI; in FrontierMath, OpenAI exclusively held 237 of 290 private problems, tier 4 was excluded, and the agent had browser and terminal access while comparison models did not. The SpreadsheetBench environment (OSX/LibreOffice) differed from the benchmark authors' setup (Windows/Excel), possibly affecting scores. The blog states the product is early-stage, with slide generation in beta and format/export deviations, and OpenAI cautions that agentic systems carry higher overall risk, including prompt injection and sensitive data handling.

[Source](https://openai.com/index/introducing-chatgpt-agent)
