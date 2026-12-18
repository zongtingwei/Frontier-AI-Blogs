---
article_id: d5d36adbb328c2b54918
source_content_hash: fe6d143b02e51765d3c5c6c52b2925b853a2507c38abec8c715300e7614042ce
source_summary_hash: f35a703108462c9543ea4051d0354d2506a2a9dd6a06b810c3dad16828703ff1
generated_at: '2026-12-18T01:59:33+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: running on a computing cluster of 80 machines and 1,440 CPU cores
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:41+00:00'
  input_hash: 3c1b60c53613c72e881162e982969c070e98c7a9655454599bbb185f295ef467
---

# Evolution strategies as a scalable alternative to reinforcement learning

OpenAI describes using evolution strategies (ES) to optimize policy network parameters: each iteration perturbs the parameter vector with Gaussian noise to generate roughly 100 candidates, independently evaluates each candidate's total return, and updates parameters as a return-weighted sum, requiring no backpropagation. On MuJoCo and Atari benchmarks, ES trained a 3D humanoid walker in 10 minutes on 1,440 CPU cores (versus about 10 hours for A3C on 32 cores), and 720 cores for 1 hour on Atari matched A3C trained for a day, though ES is at least about 10x less efficient per sample. Advantages include high parallelism (only scalars need to be communicated), fewer hyperparameters, and robustness to sparse rewards; a key limitation is that parameter perturbations must change behavior to produce gradient signal.

## Practical use

Helps researchers evaluate ES as an alternative in distributed RL settings; the post includes a short code example of the core algorithm and open-sourced a GitHub starter codebase and paper (arXiv:1703.03864) for reproduction.

## Evidence and limitations

The conclusions apply only to RL settings requiring sampled estimates of expected reward gradients; supervised learning is unaffected, and using ES to estimate gradients on MNIST can be up to 1000x slower than backpropagation. Results were OpenAI's experimental report at the time: ES did not beat TRPO on some MuJoCo tasks and struggled with exploration on tasks like Montezuma's Revenge.

[Source](https://openai.com/index/evolution-strategies)
