---
article_id: d88172f68122de3449fa
source_content_hash: da0ec623180f243730a991c9a98e66350153a65dc20d67d2cefbb36083ab05e5
source_summary_hash: 0202ba0260d599fe24d911a86dcb715d7ed424691e64d14349c189e02ebd45a8
generated_at: '2026-12-04T12:16:00+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: It generates output up to 30% faster than Fable 5.1 and costs less
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:01+00:00'
  input_hash: a86839b836c21f2da805fa0f1c045df275b948ed682751097bf5d63a4cfa9af7
---

# Claude Fable 5.2 and Claude Mythos 5.2 Release Notes

The changelog positions Claude Fable 5.2 for ambitious, open-ended technical work such as software migrations lasting hours. It reports output generation up to 30% faster than Fable 5.1 and prices of $8 and $40 per million input and output tokens, down from $10 and $50, while recommending Claude Opus 5.5 as the starting point for most coding and knowledge work. Users could select it in the model selector, run `/model fable` in Claude Code 2.1.321 or later, or call `claude-fable-5-2`; it offered a 1M-token context window and 128K maximum output tokens on the Claude API, Claude Platform on AWS, Amazon Bedrock, Google Cloud, and Microsoft Foundry. Claude Mythos 5.2 was the same model for organizations in the Cyber and Life Sciences Verification Programs, and Claude Security used it for scanning. Computer use with Fable 5.2 required `computer_toolset_20260801`, except on Amazon Bedrock, and an advisor used through the advisor tool had to be Fable 5.2 or Claude Mythos 5.2.

## Practical use

The notes support model selection, cost estimation, and platform integration by specifying versions, pricing, context and output limits, and compatibility requirements for computer use and the advisor tool.

## Evidence and limitations

The 30% figure is an official maximum speedup relative to Fable 5.1, not a result guaranteed for every task or a quality evaluation. Mythos 5.2 was restricted to organizations in the named verification programs, and tool use carried specific toolset and advisor-model constraints.

[Source](https://claude.com/changelog/claude-fable-5-2-and-mythos-5-2)
