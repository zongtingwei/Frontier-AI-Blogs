# Five Concrete Research Problems in AI Safety

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/a3ac7eda67026d6d95f2182b1202ac371b7d9feabcc10a48dc90e417fbac023e.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2016-07-25

The report defines machine-learning accidents as unintended harmful behavior arising from system design or learning, using a fictional cleaning robot to organize five problems—negative side effects, reward hacking, scalable oversight, safe exploration, and robustness to distributional shift—under three sources: misspecified objectives, costly evaluation of the true objective, and insufficient learning or data; reinforcement learning, environmental complexity, and greater autonomy may amplify these risks. It reviews and proposes impact regularization, reward cross-checking, semi-supervised and active reward learning, risk-sensitive optimization, expert demonstrations, simulated exploration, and safe-region constraints; for distributional shift, it compares importance weighting, partially specified models, unsupervised risk estimation, and training across multiple distributions, emphasizing both maintaining performance and recognizing failures so systems can act conservatively or request human help. Its main contributions are a taxonomy and experimental agenda, including tests of side-effect transfer in environments with random obstacles, learning-efficiency comparisons with rewards supplied in only a random 10% of episodes, and confidence-calibration evaluations on noisy and accented speech; these are proposed experiments, not validated results reported in the paper.

## Practical use

The report provides a risk taxonomy and experimental design reference for autonomous agents. It supports separate checks of whether task rewards omit environmental harm, limited feedback supports learning, exploration permits recovery, and systems can recognize errors and calibrate confidence after distribution changes.

## Evidence and limitations

The report primarily reviews literature and proposes research, without new quantitative validation on a unified benchmark. Many approaches remain preliminary and depend on assumptions about rewards, models, or safe regions; they cannot replace system-specific testing, and the report does not comprehensively cover privacy, fairness, malicious misuse, or related issues.

[Source](https://arxiv.org/pdf/1606.06565)
