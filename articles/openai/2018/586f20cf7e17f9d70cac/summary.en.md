---
article_id: 586f20cf7e17f9d70cac
source_content_hash: 1ab553dffc13006c57bbee52522b0bf397f77e9cef5af97b6769a28fc3b578ed
source_summary_hash: 88b65894a9f729a0be0f3abaabf7bf43cce1582bcf1437e87d3ae6e69a93a1fd
generated_at: '2026-12-19T06:35:55+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: exceeds average human performance on Montezuma’s Revenge
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:03+00:00'
  input_hash: d207b9015a729bf70329051a480d2bee69ddd157e757190badeb8553a44c4245
---

# Reinforcement Learning with Prediction-Based Rewards

This post describes OpenAI's Random Network Distillation (RND) exploration method, where an agent predicts the output of a fixed randomly initialized neural network on the next state, with prediction error serving as an intrinsic exploration reward. Because the prediction target is deterministic and within the predictor's representable range, the method avoids the noisy-TV problem that plagued earlier next-state-prediction approaches. On Montezuma's Revenge, large-scale experiments with 1024 rollout workers averaged 10K return over 9 runs (best 14.5K), finding 20-22 rooms each time; in smaller long-running experiments, one run reached 17.5K, cleared the first level, and found all 24 rooms, exceeding average human performance on that game for the first time.

## Practical use

Useful for understanding how to design prediction-error-based intrinsic rewards and how to handle intrinsic and extrinsic reward streams separately using PPO with dual value heads. A reference implementation reproducing the paper's results is released, and the post shows that implementation details (feature saturation, reward scaling, bug fixes) significantly affect performance.

## Evidence and limitations

Results are self-reported Atari experiments, with notable variation across experimental scales and runs. The related curiosity-based learning work without environment rewards, done with UC Berkeley and tested in over 50 environments, showed agents achieving game goals in only some environments with uneven behavior; future directions are merely author suggestions.

[Source](https://openai.com/index/reinforcement-learning-with-prediction-based-rewards)
