---
article_id: 644947bc39658025497c
source_content_hash: 085f4124cfac903742900ea60cce512e302db51ab3ccb805d1dccf3c4bf71b7a
source_summary_hash: 9b51f0a89e5ee53f5007fdac4c32fa2301c6f3ede601f05d08ec86bc8b003e37
generated_at: '2026-11-16T08:45:45+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: while current LLMs perform well in Python bug-fixing, their average
  success rate for other languages
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:49:03+00:00'
  input_hash: f4ae664f675f894a0205caae72f734ab641a33b0db9d45d05fda8a3271e4a430
---

# Multi-SWE-bench: First Multilingual Code Fix Benchmark Open Source

ByteDance's Doubao (Seed) team open-sourced Multi-SWE-bench in April 2025, extending SWE-bench to cover Java, TypeScript, JavaScript, Go, Rust, C, and C++ for the first time. It includes 1,632 fix tasks from real GitHub issues across Easy, Medium, and Hard difficulty levels, built via repository filtering, PR collection, Docker environment setup, a three-stage testing pipeline, and cross-review by pairs among 68 annotators. Team experiments show that mainstream models generally achieve average fix success rates below 10% on languages other than Python, with success rates declining as task difficulty increases.

## Practical use

It can be used to evaluate LLMs' automated bug-fixing and cross-language generalization beyond Python; its five-stage data construction pipeline and Multi-SWE-RL's 4,723 reproducible instances serve as references for building code RL training environments; the paper, code, leaderboard, and dataset are all public.

## Evidence and limitations

Results come from the team's own reported experiments and reflect model capabilities at the time; instances cover only open-source repository scenarios in seven languages and do not represent all development tasks; data construction and evaluation were based on the models and toolchains available then.

[Source](https://seed.bytedance.com/en/blog/multi-swe-bench-first-multilingual-code-fix-benchmark-open-source)
