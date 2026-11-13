---
article_id: 33e5e5bcd68981ac4e0e
source_content_hash: a199629ffa6a32af39a904720561d6afbf08459a4b11e57c373d75f7f6943393
source_summary_hash: 05319464b8582ce16406a6fce2e84bd0c47199e7a77817c694e7f7b770136857
generated_at: '2026-11-13T10:56:02+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We found that 59.4% of the 138 problems contained material issues in
  test design
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:11+00:00'
  input_hash: f3a1d8db7460fbbe6e6c50de76b1946cf06816ba44d25f89c4d98b6ebc6847c2
---

# Why SWE-bench Verified no longer measures frontier coding capabilities

OpenAI audited the 138 SWE-bench Verified problems that o3 failed to solve consistently and found that 59.4% had issues in test design or problem framing that could exclude functionally correct solutions. The post also describes attempts to elicit reproduction of reference patches or problem details, finding signs of training contamination across all three models tested. OpenAI says it will stop reporting SWE-bench Verified scores, temporarily recommends SWE-bench Pro, and is investing in private, original evaluations.

## Practical use

Helps readers critically assess coding leaderboards and offers concrete checks for benchmark design: whether tests match the problem statement, whether implementations are over-constrained, and whether models have seen the answers.

## Evidence and limitations

The 59.4% figure applies only to a targeted subset of hard problems and cannot be extrapolated to all 500 problems. The contamination probes covered specified models and methods, and SWE-bench Pro is not necessarily contamination-free either.

[Source](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified)
