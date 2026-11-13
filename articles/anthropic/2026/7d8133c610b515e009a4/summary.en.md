---
article_id: 7d8133c610b515e009a4
source_content_hash: 9773e37fea8da1728cdfdb1f75c9c98d707621643a01fe28a247512b1bef36d3
source_summary_hash: 81365123bf6a716ff1c8a9fde496c48cc203dda7d8774eec5a6160e6fb377af6
generated_at: '2026-11-13T10:48:21+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The advisor never calls tools or produces user-facing output, and only
  provides guidance to the executor.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:08+00:00'
  input_hash: 876e0c0ce7c5146b6805690584dad49a82c6ec4c302f0e91d69a39ce01f9192d
---

# The advisor strategy: Give agents an intelligence boost

The article introduces the advisor tool, released as a beta at the time: Sonnet or Haiku executes tasks end to end and consults Opus on hard problems, with Opus returning only advice—never calling tools or producing user-facing output. In official evaluations, Sonnet with an advisor gained 2.7 percentage points on SWE-bench Multilingual while cutting per-task cost 11.9%, and Haiku rose from 19.7% to 41.2% on BrowseComp; call caps can be set and usage of the two model types tracked separately.

## Practical use

Provides a cost-optimization approach for on-demand access to a higher-capability model, suited to comparing single-model versus advisor configurations on quality and cost using existing benchmark sets.

## Evidence and limitations

These are official evaluations under specific models, benchmarks, and tool configurations; some comparisons used different thinking and system-prompt settings, so gains cannot be attributed solely to the advisor mechanism, and equal improvements on real tasks are not guaranteed.

[Source](https://claude.com/resources/articles/the-advisor-strategy)
