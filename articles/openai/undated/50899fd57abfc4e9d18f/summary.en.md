---
article_id: 50899fd57abfc4e9d18f
source_content_hash: 2c2c33e048a8089708653b215522cb091a69f2599786d6226e1c316f6af2e90a
source_summary_hash: 569f1280c99228294c168658637c35d46c3005cd2de4b82d962c3bcaee228ed7
generated_at: '2026-12-11T03:20:26+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'we find that agents create a self-

  supervised autocurriculum inducing multiple distinct rounds of emergent strategy'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:21:18+00:00'
  input_hash: 0030734d8a5bb412cebdfa96e79c9f2e18677f7d0d93cc9d0f8610cfed82e4c1
---

# Emergent Tool Use from Multi-Agent Autocurricula

OpenAI's ICLR 2020 hide-and-seek experiments in MUJOCO trained two teams (hiders and seekers) with only vision-based team rewards and PPO self-play, with no explicit tool-use incentives. Six strategy phases emerged sequentially: chase/evade, box fort building, seekers using ramps to jump into shelters, hiders locking ramps, seekers 'surfing' boxes into shelters, and hiders locking all boxes. The default model (batch 64,000, 1.6M parameters) needed 132.3 million episodes (31.7 billion frames) and 34 hours of training to reach the fourth phase; batch sizes of 16,000 and 8,000 failed to converge. Compared to intrinsic motivation baselines, count-based exploration degraded under high-dimensional state representations and RND performed slightly better. The authors also propose a transfer evaluation framework with five intelligence tests (object counting, lock-and-return, sequential lock, blueprint construction, shelter construction), where hide-and-seek pretraining beat from-scratch training and count-based exploration on 3 of 5, but not by significant margins; the authors attribute this to entangled skill representations that are hard to fine-tune. Appendices cover environment randomization dependence, alternative game variants, and zero-shot generalization results.

## Practical use

Useful for understanding how multi-agent competition can spontaneously produce tool use and strategy-counterstrategy cycles without hand-designed rewards. The transfer evaluation suite and open-source environment code offer a reusable evaluation approach and starting point for research on open-ended multi-agent autocurricula.

## Evidence and limitations

Results are validated only in this specific physical environment and its variants, with a limited policy space (the authors believe no more than six phases); sample requirements are extremely large. Transfer gains are modest and some tasks do not beat baselines; agents exploit imprecision in the physics simulation, and the work is a proof of concept without real robots.

[Source](https://arxiv.org/pdf/1909.07528)
