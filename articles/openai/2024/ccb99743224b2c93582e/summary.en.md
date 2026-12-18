---
article_id: ccb99743224b2c93582e
source_content_hash: fb8328c8a5ecc9981a6c4f86f4ec7d89fb68784ff64220547fccd6159983dac4
source_summary_hash: 6b42967ac8b9a80e4669b3b6c645c0d5b3d4a0ca4f42de4b58bd71931d80aaf6
generated_at: '2026-12-18T01:58:55+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: JetBrains uses OpenAI’s API to build its fastest-growing product ever.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:28+00:00'
  input_hash: 6339a5430ac9f9de7bc9c39d00ea989713547f71ab3260ebebd2e9dab2fdb8b4
---

# How JetBrains Built AI Assistant on the OpenAI API

This blog describes how JetBrains integrated the OpenAI API into its IDE products (such as PyCharm and IntelliJ IDEA) as AI Assistant. After comparing several LLM providers, JetBrains chose OpenAI based on advanced reasoning capabilities, technical support, and performance on metrics like latency, accuracy, and throughput. According to a survey at the time, 77% of developers felt more productive, 71% completed tasks faster, and 78% reduced time spent finding information; AI Assistant became the fastest-growing product in the company's 24-year history.

## Practical use

Shows JetBrains' evaluation criteria for choosing an LLM provider (reasoning ability, support, performance metrics) and AI Assistant's concrete features—generating tests and variable names, writing business logic in natural language, generating documentation and commit messages, explaining and refactoring code, and explaining errors with suggested fixes—useful as a reference for designing IDE AI features.

## Evidence and limitations

The content comes from an official OpenAI customer case study, and the productivity figures are JetBrains' self-reported survey results with no stated sample size or control methodology, so they do not represent objective performance benchmarks. The newly mentioned features (project structure generation, terminal workflow automation) were prototypes at the time, reflecting planned direction only.

[Source](https://openai.com/index/jetbrains)
