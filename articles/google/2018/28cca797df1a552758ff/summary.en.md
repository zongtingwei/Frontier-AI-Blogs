---
article_id: 28cca797df1a552758ff
source_content_hash: 9d7ef28f27ba25938870466f23171f482cb6ceb3709863bedba067450f443c71
source_summary_hash: 569f585aa36404d163108fdcc4435b4975f93489769e04a60f4d2aad161f3b3e
generated_at: '2026-11-16T15:50:47+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the actors interact with their own instances of the environment by
  selecting actions according
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:39+00:00'
  input_hash: cba16dda270aeb1e8c138a4d789f6430d3835c96e5ae9a8ce1655e751261315b
---

# Distributed Prioritized Experience Replay

The report presents Ape-X, a distributed architecture that decouples acting and learning in deep RL: hundreds of actors interact with their own environment instances on CPUs, generate experience under a shared network policy, compute initial priorities, and write to a shared centralized replay memory, while a single GPU learner samples the most useful experience by priority, updates the network, and periodically pushes parameters back to actors. Combining this framework with DQN variants (double Q-learning, multi-step returns, dueling networks) yields Ape-X DQN, and with DDPG yields Ape-X DPG. On Atari's 57 games, Ape-X DQN with 360 actors (~50K FPS data generation) and a soft replay cap of 2 million transitions reached 434% median human-normalized score (no-op starts) and 358% (human starts) after 5 days of training, surpassing Rainbow and C51 baselines without per-game tuning; scaling experiments show continuous improvement from 8 to 256 actors, and ablations indicate the main gains come from exploration via more data and reduced overfitting, not from recency or policy diversity alone.

## Practical use

Valuable for distributed RL system designers: it provides actor/learner pseudocode, a TensorFlow implementation of data storage and priority sampling, batching communication and compression strategies, system bottlenecks (CPU as the main replay-server bottleneck), fault tolerance, and systematic experiments on replay capacity, actor count, and exploration diversity.

## Evidence and limitations

Results come from Atari's 57 games and four DeepMind Control Suite continuous-control tasks (Humanoid, Manipulator) in simulation, not real-world data, and Ape-X requires scenarios where data can be generated in parallel—the report explicitly notes it does not suit settings with expensive data acquisition. Baseline scores are taken from their original papers, so experimental setups may not be fully comparable; one training divergence (Wizard Of Wor at replay size 250K in Figure 5) was an incidental observation in auxiliary experiments.

[Source](https://arxiv.org/pdf/1803.00933)
