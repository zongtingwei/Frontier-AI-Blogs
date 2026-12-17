---
article_id: 644947bc39658025497c
source_content_hash: 964a5b8bf23150ce685877ebc41a08d9b8b185bb445eebdba39bfe97c85c01af
source_summary_hash: 17fa73bd70af315ec267afd02275614efd0359f9935f63e7d602918baa5a0478
generated_at: '2026-12-16T12:54:17+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: The dataset is entirely sourced from GitHub issue, which took nearly
  a year to build
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T12:54:17+00:00'
  input_hash: 9a66ad81bce1c48a54917588d359454404dfb82b24075e67aafa8c6085536d41
---

# Multi-SWE-bench: A Multilingual Code-Repair Benchmark

Multi-SWE-bench extends real GitHub issue repair to Java, TypeScript, JavaScript, Go, Rust, C, and C++, with 1,632 difficulty-graded samples containing repair patches and reproducible Docker test environments. Construction used five stages of screening and testing, followed by dual annotation and cross-checking involving 68 annotators. In the team's experiments, average repair success rates in languages other than Python were generally below 10%; the accompanying Multi-SWE-RL release provided 4,723 reproducible instances.

## Practical use

It supports comparisons of models' ability to locate and repair real defects across languages and provides environments, automatic evaluation, and tooling for reinforcement learning with coding agents.

## Evidence and limitations

The success rates come from the team's experiments and cannot be generalized to every model. Seven languages and filtered GitHub PRs do not cover all software-engineering settings, while additional languages and community expansion were future plans at publication.

[Source](https://seed.bytedance.com/en/blog/multi-swe-bench-first-multilingual-code-fix-benchmark-open-source)
