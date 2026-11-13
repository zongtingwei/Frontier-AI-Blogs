---
article_id: 493a035651d970dd6b1c
source_content_hash: 3b754443f8397eb36deea053120f4869717de49587a9115b652b0dd5153a1d89
source_summary_hash: 312874c713e9e6fdcd37756114ed455a20e751e450511ace6a16012341a08c11
generated_at: '2026-11-13T15:53:32+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We can categorize safety problems according to where in the process
  things went wrong.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:13+00:00'
  input_hash: c18f2e5670b768d84782bff9cb620b4f46c0cd519a9ab80bf00fb20d5c42e797
---

# Five Concrete Research Problems in AI Safety

The report defines machine-learning accidents as unintended harmful behavior arising from system design or learning, using a fictional cleaning robot to organize five problems—negative side effects, reward hacking, scalable oversight, safe exploration, and robustness to distributional shift—under three sources: misspecified objectives, costly evaluation of the true objective, and insufficient learning or data; reinforcement learning, environmental complexity, and greater autonomy may amplify these risks. It reviews and proposes impact regularization, reward cross-checking, semi-supervised and active reward learning, risk-sensitive optimization, expert demonstrations, simulated exploration, and safe-region constraints; for distributional shift, it compares importance weighting, partially specified models, unsupervised risk estimation, and training across multiple distributions, emphasizing both maintaining performance and recognizing failures so systems can act conservatively or request human help. Its main contributions are a taxonomy and experimental agenda, including tests of side-effect transfer in environments with random obstacles, learning-efficiency comparisons with rewards supplied in only a random 10% of episodes, and confidence-calibration evaluations on noisy and accented speech; these are proposed experiments, not validated results reported in the paper.

## Practical use

The report provides a risk taxonomy and experimental design reference for autonomous agents. It supports separate checks of whether task rewards omit environmental harm, limited feedback supports learning, exploration permits recovery, and systems can recognize errors and calibrate confidence after distribution changes.

## Evidence and limitations

The report primarily reviews literature and proposes research, without new quantitative validation on a unified benchmark. Many approaches remain preliminary and depend on assumptions about rewards, models, or safe regions; they cannot replace system-specific testing, and the report does not comprehensively cover privacy, fairness, malicious misuse, or related issues.

[Source](https://arxiv.org/pdf/1606.06565)
