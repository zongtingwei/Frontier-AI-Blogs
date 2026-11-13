# Dexterous In-Hand Manipulation with a Five-Fingered Robotic Hand Through Reinforcement Learning in Simulation

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/da6ec44dd0941d674ec58334ff630f83d7bd19e6062ab2837ccfa0b3b94f6f73.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report studies transferring an object-reorientation policy trained entirely in simulation to a physical Shadow Dexterous Hand, using MuJoCo, PPO, an LSTM policy with memory, and an asymmetric actor-critic, with randomized friction, mass, observation noise, action delays, and visual appearance; finger switching, multi-finger coordination, and use of gravity emerge without human demonstrations. A separate convolutional vision network trained on synthetic images estimates object pose from three RGB cameras, while fingertip positions still come from motion capture; each physical policy is tested ten times, with a cap of 50 consecutive successful rotations per trial, yielding cube medians of 13 with motion capture, 11.5 with visual pose estimation, and 28.5 with the wrist pitch joint locked, versus 5 for an octagonal prism using motion capture. In ablations, removing all randomization reduces the physical cube-rotation median to 0, while removing either physics randomization or randomization for unmodeled effects reduces it to 2; full randomization raises the experience needed for comparable simulation performance from roughly 3 to 100 years, physical performance remains below simulation performance, and hardware damage and object shape constrain generalization.

## Practical use

The report provides references for sim-to-real randomization, policies with memory, the division of responsibilities between visual pose estimation and control, and evaluation through consecutive successes and ablations. Its compute configurations and experience requirements help estimate replication costs.

## Evidence and limitations

Physical evaluation includes only ten trials per policy, some comparisons occur at different times when repairs may have changed hardware conditions, and the 50-success cap limits conclusions about sustained reliability; the vision setup still requires fingertip motion capture and controlled backgrounds. The octagonal prism requires fine-tuning, the sphere achieves only a few consecutive rotations, and a unified policy for arbitrary objects is not demonstrated; simulation training does not eliminate physical calibration, and the interpretation that memory enables online adaptation remains speculative.

[Source](https://arxiv.org/pdf/1808.00177)
