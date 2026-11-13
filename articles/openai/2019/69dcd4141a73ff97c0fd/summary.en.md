---
article_id: 69dcd4141a73ff97c0fd
source_content_hash: df2c73af2a81f7e6e48ae024b08034828edfaa7766d3318438b5af700dfe101e
source_summary_hash: cd7e9646ef9546d722c8948771d898bf048956c0a8e8e3812c77b301b0193711
generated_at: '2026-11-13T10:50:26+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: ADR starts with a single, nonrandomized environment, wherein a neural
  network learns to solve Rubik’s Cube.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:58+00:00'
  input_hash: 98720c24caeb3a85eb6384a77cd2f9fbb782f549470d33dc666d6d9f0dbe14f3
---

# Solving Rubik's Cube with a Robot Hand

The article describes transferring a network trained entirely in simulation to a real robot hand, using reinforcement learning for control and the Kociemba algorithm to choose solving moves. Automatic domain randomization (ADR) widens physical and visual parameter variation as learning progresses, letting the system adapt to sim-to-real differences and some unseen perturbations. Per the official report, success rates were 60% on easier scrambles needing 15 face turns and 20% on the hardest scrambles needing 26; systematic analysis of rapid adaptation was done separately in simulation.

## Practical use

Offers an approach to automatic expansion of training distributions for sim-to-real transfer in dexterous manipulation, and shows how to separately assess full-task success, perturbation robustness, and the adaptation process.

## Evidence and limitations

The system can still drop the cube or time out; solving moves come from a dedicated algorithm, so planning cannot be attributed to the neural network alone, and the simulation adaptation experiments do not constitute validation of general robot capability.

[Source](https://openai.com/index/solving-rubiks-cube)
