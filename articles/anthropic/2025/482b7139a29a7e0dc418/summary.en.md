---
article_id: 482b7139a29a7e0dc418
source_content_hash: 7b0d67bf3b18f5a85cae64557b2e711a5e259b67029b668fa1e87e44289ff8e8
source_summary_hash: 19e34d0201a83c23228198461da9317a101b9c1f8454140f86510e429aff5fb4
generated_at: '2026-11-13T10:49:32+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Real world defensive security is more complicated in practice than
  our evaluations can capture.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:17+00:00'
  input_hash: 066aeb412fec768eedc674a2673f2dd8030a69030259ca77c3032189451d9c61
---

# Building AI for cyber defenders

Anthropic describes training work for vulnerability discovery, patching, and simulated infrastructure testing, reporting Sonnet 4.5 matches or exceeds Opus 4.1 on several cybersecurity benchmarks. In official testing, Cybench pass rate was 76.5% with ten attempts per task; CyberGym scored 28.9% under a $2 per-vulnerability budget, rising to reproducing bugs in 66.7% of programs with relaxed constraints and thirty attempts. The post also covers preliminary patch research and partner feedback, urging defenders to build evaluations that reflect real workloads.

## Practical use

Helps security teams understand how attempt counts and cost budgets affect benchmark results, and to design separate evaluations for vulnerability discovery, patch validation, and actual defensive work.

## Evidence and limitations

Benchmarks and simulated tasks do not represent complex production environments. In the patch research, 15% of semantic-equivalence judgments came from model self-assessment against human patches, possibly missing other valid fixes, and partner benefits are self-reported cases.

[Source](https://www.anthropic.com/research/building-ai-cyber-defenders)
