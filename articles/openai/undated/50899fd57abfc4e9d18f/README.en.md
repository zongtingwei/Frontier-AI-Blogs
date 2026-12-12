# Emergent Tool Use from Multi-Agent Autocurricula

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/7eb65d9f1a43b89d22c89aff79c8efc2d24eef906a16e9bba8b9826722460f7e.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

OpenAI's ICLR 2020 hide-and-seek experiments in MUJOCO trained two teams (hiders and seekers) with only vision-based team rewards and PPO self-play, with no explicit tool-use incentives. Six strategy phases emerged sequentially: chase/evade, box fort building, seekers using ramps to jump into shelters, hiders locking ramps, seekers 'surfing' boxes into shelters, and hiders locking all boxes. The default model (batch 64,000, 1.6M parameters) needed 132.3 million episodes (31.7 billion frames) and 34 hours of training to reach the fourth phase; batch sizes of 16,000 and 8,000 failed to converge. Compared to intrinsic motivation baselines, count-based exploration degraded under high-dimensional state representations and RND performed slightly better. The authors also propose a transfer evaluation framework with five intelligence tests (object counting, lock-and-return, sequential lock, blueprint construction, shelter construction), where hide-and-seek pretraining beat from-scratch training and count-based exploration on 3 of 5, but not by significant margins; the authors attribute this to entangled skill representations that are hard to fine-tune. Appendices cover environment randomization dependence, alternative game variants, and zero-shot generalization results.

## Practical use

Useful for understanding how multi-agent competition can spontaneously produce tool use and strategy-counterstrategy cycles without hand-designed rewards. The transfer evaluation suite and open-source environment code offer a reusable evaluation approach and starting point for research on open-ended multi-agent autocurricula.

## Evidence and limitations

Results are validated only in this specific physical environment and its variants, with a limited policy space (the authors believe no more than six phases); sample requirements are extremely large. Transfer gains are modest and some tasks do not beat baselines; agents exploit imprecision in the physics simulation, and the work is a proof of concept without real robots.

[Source](https://arxiv.org/pdf/1909.07528)
