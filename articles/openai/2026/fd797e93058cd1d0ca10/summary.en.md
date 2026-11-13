---
article_id: fd797e93058cd1d0ca10
source_content_hash: 3c9b28204dfe2975bac24b95425569efd953f0160b17c92f597f4212cbe7dc6e
source_summary_hash: 086f36950b26be75ff4560f6727ede3f25dc07a52ac4b36ea8511b9012d38e72
generated_at: '2026-11-13T10:48:04+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We judged and independently reproduced each submission on the record-track
  leaderboard
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:07+00:00'
  input_hash: 05a83b16e60c27068d12a82a4125baa483af8f3a65a603b6a4db9fd26df35c03
---

# What Parameter Golf taught us

Parameter Golf challenged participants to lower held-out loss on a fixed FineWeb dataset under constraints of 16 MB combined model weights and training code, trained for 10 minutes on 8 H100s. The organizers review over two thousand submissions from more than a thousand people over eight weeks, showcasing training tuning, quantization, test-time training, and new modeling ideas, and say they independently reproduced record-track leaderboard submissions. Coding agents lowered the barrier to experimentation but also caused a flood of trivial changes, spread of rule-violating ideas, and review burden, prompting the organizers to use Codex to triage reviews.

## Practical use

Useful for studying optimization routes under constrained compute and storage, and as a reference for designing reproducible competitions, separating technical innovation from scoring tricks, and handling agent-generated submissions.

## Evidence and limitations

Results are limited to the specified dataset, budget, and competition rules and cannot be directly extrapolated to general model capability; non-record-track recommendations were based on technical interest rather than ranking, and the claim that agents lowered the entry barrier is not from a controlled experiment.

[Source](https://openai.com/index/what-parameter-golf-taught-us)
