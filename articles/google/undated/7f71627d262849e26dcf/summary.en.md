---
article_id: 7f71627d262849e26dcf
source_content_hash: 6df11872dc54c85d42aa06e032321ce52178a55f57626d76fbe9288e7bb009a8
source_summary_hash: 360672f6836f462ff82264f93c09ce8846140baeb2258f96e36e5fcd1616561e
generated_at: '2026-11-16T15:52:03+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: developed stable spatial activity profiles similar to neurons within
  the entorhinal
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:39+00:00'
  input_hash: 344a743d19b24d6c6d3510fa7a1e0e5cc9b10a5366dd09416e4b2f73e84cec8a
---

# Vector-based Navigation using Grid-like Representations in Artificial Agents

This report (Banino, Barry et al., DeepMind and University College London) trained an LSTM via supervised learning to perform path integration in a 2.2m×2.2m square environment; a dropout-regularized linear layer spontaneously developed grid-cell-like units (129 of 512 units, 25.2%, with grid scales in three clusters at roughly a 1.5 ratio, centers around 47cm, 70cm, and 106cm), plus head-direction-like (10.2%) and border-like cells (8.7%); across 100 retrainings grid-like units averaged 23%, and they did not emerge without dropout. The grid network was then embedded in an A3C deep RL architecture with a visual module (providing position and heading inputs with 5% probability to correct drift), achieving 12cm mean localization error over 15-second trajectories in a Morris water maze-style square arena (88cm for an untrained network). In procedurally generated multi-room environments goal-driven and goal-doors (with randomly changing doors), the grid-cell agent scored 346.5 and 284.30 averaged over 100 episodes, exceeding place-cell agents (258.76, 90.53), A3C (137.00, 48.69), and human experts (261, 240.5), and generalized to larger 11×17 environments without retraining. Four experiments—replacing goal grid codes with fake ones, removing goal codes, decoding Euclidean distance and goal direction (grid-cell agents showed significantly higher decoding correlations), and selectively silencing the most grid-like units (score 126.1 vs 152.5)—support the vector navigation hypothesis, and in probe mazes only the grid-cell agent took shortcuts.

## Practical use

Shows how grid-like representations emerge spontaneously from a path integration task and can be used for deep RL navigation. Its architecture (LSTM + dropout linear layer + visual module + A3C), experimental designs (fake goal codes, unit lesions, metric decoding), and neuroscience-style unit analyses (gridness, border score, field shuffle permutation tests) are directly reusable for research on spatial representations, RL navigation, and neuroscience-AI intersections.

## Evidence and limitations

Results come from agents in simulated environments (DeepMind Lab), not real robots or biological experiments. Human experts were tested after only 10 episodes of training and 20 test episodes, far less than the network's training, and the authors themselves note the human-machine comparison is only a rough benchmark; in lesion experiments the goal grid code had dropout applied during training, so the network had some robustness to lesions, which the authors acknowledge may explain the small lesion effect; the report explicitly states the experiments were not designed to reveal how grid cells develop in the brain (backpropagation has limited biological plausibility); the deep RL code was not open-sourced due to proprietary dependencies, with only the supervised learning part promised for later release.

[Source](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/navigating-with-grid-like-representations-in-artificial-agents/Vector-based%20Navigation%20using%20Grid-like%20Representations%20in%20Artificial%20Agents.pdf)
