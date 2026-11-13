---
article_id: 9b28c722bafb7cb5c293
source_content_hash: 656cb8d20231459c680b37d76ee588ff50513961a12a668a08337125ef21403f
source_summary_hash: 513d7793d7e369d11daede5c11878a745295f5e2400636b0d502abd3aa7ccfa2
generated_at: '2026-11-13T15:45:41+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: we observe that when we optimize for a learned proxy of the gold reward
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: 31d811b3c3606c411aad4ddf8231cafe0bd665d293d37fa814a1b797febd8069
---

# Scaling Laws for Reward Model Overoptimization: A Synthetic Experimental Evaluation

The report studies why continued optimization of a proxy reward can first improve and then degrade performance against a reference objective, using a 6-billion-parameter 'gold-standard' reward model in place of human judgments in the InstructGPT task setting to generate 100,000 paired comparisons, hold out 10% for testing, train proxy reward models with 3 million to 3 billion parameters, and optimize policies through PPO reinforcement learning and best-of-n sampling. Defining distance d as the square root of the KL divergence between the optimized and initial policies, it fits gold-standard rewards with d(α−βd) for sampling and d(α−βlog d) for reinforcement learning, finds coefficients that vary smoothly with proxy-model size, and prospectively validates a sampling relationship fitted on at most 1,000 candidates out to 60,000 candidates; larger reward models and more data generally improve gold-standard scores and reduce overoptimization. Comparing two policy sizes, the larger policy starts from better performance but shows a similar proxy–gold score gap and KL distance at peak reward; reinforcement learning uses more KL divergence to achieve a similar degree of optimization, while explicit KL penalties mainly act like early stopping in this setting without improving the gold-reward–KL frontier, a potentially hyperparameter-sensitive finding that should not be treated as a universal law of real human preferences.

## Practical use

The work offers a quantitative reference for studying reward distortion in RLHF and comparing the effects of reward-model size, annotation volume, and optimization strength. It highlights the need to track both proxy rewards and independent reference scores instead of interpreting rising proxy scores alone as quality improvements.

## Evidence and limitations

The gold standard is itself a model whose scores do not equal true human intentions, and correlations among models in this synthetic setup may affect transferability; experiments mainly concern the InstructGPT setting, PPO, and best-of-n sampling, with only two policy sizes compared. The reinforcement-learning fit does not apply near the origin, gains from iterative RLHF are derived under simplifying assumptions, and adversarial reward manipulation was not validated.

[Source](https://arxiv.org/pdf/2210.10760)
