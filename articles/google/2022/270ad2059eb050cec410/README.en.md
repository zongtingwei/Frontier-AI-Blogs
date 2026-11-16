# From Motor Control to Embodied Intelligence: Reusing Biological Motion Skills with NPMP

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-08-31

A neural probabilistic motor primitive (NPMP) learns by imitating human or animal motion-capture data, encoding future trajectories as motor intentions that a low-level controller converts into actions. Once trained, the controller can be reused by a high-level controller. The approach enabled simulated humanoids to develop coordinated football play and, using vision, carry boxes, catch and throw balls, and complete maze tasks. Controllers trained from human and dog data were also deployed on OP3 and ANYmal B robots, enabling joystick-steered walking and natural-looking, robust ball dribbling.

## Practical use

NPMP supplies reusable motor priors for reinforcement learning, reducing unstructured trial and error while combining natural low-level movement with teamwork, visual manipulation, and longer-horizon tasks.

## Evidence and limitations

Many results were obtained in simulation, and the real-robot evidence is limited to the platforms and tasks described. More natural, stable, and efficient motion does not establish comprehensive safety across diverse environments or robots.

[Source](https://deepmind.google/blog/from-motor-control-to-embodied-intelligence)
