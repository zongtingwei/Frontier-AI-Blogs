# DeepMind Acquires MuJoCo and Opens the Robotics Physics Simulator

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-10-18

The post announces DeepMind’s acquisition of MuJoCo. At the time, a precompiled library was made freely available while the codebase was being prepared for full open sourcing under a permissive licence and community-driven maintenance. Its contact model resolves contact forces using the convex Gauss Principle, ensuring unique solutions and well-defined inverse dynamics, with tunable parameters approximating a range of contact phenomena. As a second-order continuous-time simulator implementing the full equations of motion, it avoids sacrificing physical accuracy for stability. Its pure-C core produces deterministic results and provides scene descriptions, an API, Jacobian and inertia-matrix calculations, and biomechanical features including tendon routing, muscle activation states, and force–length–velocity curves.

## Practical use

Offers a reproducible platform for robot control, contact dynamics, and musculoskeletal simulation. MJCF scene components and examples of use through dm_control can help researchers build environments, debug algorithms, and reproduce simulations.

## Evidence and limitations

The full codebase was still being prepared for open sourcing when the announcement was published, so the post does not establish that this process was already complete. The physical phenomena and demonstrations illustrate simulation capabilities rather than validation on real robots or in biological experiments, and the authors acknowledge that they could not address every community request immediately.

[Source](https://deepmind.google/blog/opening-up-a-physics-simulator-for-robotics)
