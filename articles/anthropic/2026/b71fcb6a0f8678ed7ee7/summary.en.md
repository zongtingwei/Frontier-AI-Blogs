---
article_id: b71fcb6a0f8678ed7ee7
source_content_hash: 9ab2aad396227dcd817061400b77616623a1bdfce773333e52235dfd5db9dbde
source_summary_hash: 824dbd0e407b43c5bb458a655a0eb176d202845d01def66a37c8b149f6bf44ad
generated_at: '2026-12-13T12:40:51+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: individual developers at Anthropic migrated 10 code packages consisting
  of tens to hundreds
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:47+00:00'
  input_hash: 48daa89a9e60723c4bf38911af8fdda864aa27f7f06221b08eaaf592d2cc2587
---

# How Anthropic runs large-scale code migrations with Claude Code

Anthropic describes how, within about a month, it used Claude Fable 5, Claude Opus 4.8, and dynamic workflows to migrate 10 code packages. Two cases: Bun co-founder Jarred Sumner migrated roughly a million lines of Zig to Rust in under two weeks, with 100% of tests passing before merge and 19 regressions after merge that were fixed; Mike Krieger migrated Python to 165,000 lines of TypeScript over a weekend, cutting compile time from about 8 minutes per platform to about 2 seconds. The post outlines a six-step process—build a judge, write a rulebook, stress-test the rules, batch-translate, compile, run tests, and align behavior—with the core idea of fixing the process loop that generates code rather than fixing code one defect at a time.

## Practical use

Offers directly reusable practices for multi-agent migration: mechanically recoverable work queues, adversarial review, fixing rules by root cause instead of per-file patches, and using large models for review with small models for batch implementation to control token cost. The Bun case also provides a cost reference: about 5.9 billion input tokens and 690 million output tokens, roughly $165,000 at API pricing.

## Evidence and limitations

The data comes from two self-reported success cases in an official Anthropic blog post and has not been independently verified. Bun migration results such as memory dropping from 6,745 MB to 609 MB and a 19% smaller binary are officially reported benchmarks, and the migration still involves trade-offs (about 4% of the Rust code sits in unsafe blocks); the models and timelines reflect the situation at the time.

[Source](https://claude.com/resources/articles/ai-code-migration)
