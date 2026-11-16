---
article_id: 3088d1257266f0ca41fa
source_content_hash: 93c97d86e6bc62443aa750b49692073f5b80533908c0cfa92eb14a4a7105fb50
source_summary_hash: 823f40157263fff287c99de19d307da4a8467939c8dbcadef4def12011ac6e29
generated_at: '2026-11-16T11:12:38+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Convexity ensures unique solutions and well-defined inverse dynamics.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:38+00:00'
  input_hash: c2ff753d21565fedb527413908955eef407755d867c3d5b23a9a232f3bd24114
---

# DeepMind Acquires MuJoCo and Opens the Robotics Physics Simulator

The post announces DeepMind’s acquisition of MuJoCo. At the time, a precompiled library was made freely available while the codebase was being prepared for full open sourcing under a permissive licence and community-driven maintenance. Its contact model resolves contact forces using the convex Gauss Principle, ensuring unique solutions and well-defined inverse dynamics, with tunable parameters approximating a range of contact phenomena. As a second-order continuous-time simulator implementing the full equations of motion, it avoids sacrificing physical accuracy for stability. Its pure-C core produces deterministic results and provides scene descriptions, an API, Jacobian and inertia-matrix calculations, and biomechanical features including tendon routing, muscle activation states, and force–length–velocity curves.

## Practical use

Offers a reproducible platform for robot control, contact dynamics, and musculoskeletal simulation. MJCF scene components and examples of use through dm_control can help researchers build environments, debug algorithms, and reproduce simulations.

## Evidence and limitations

The full codebase was still being prepared for open sourcing when the announcement was published, so the post does not establish that this process was already complete. The physical phenomena and demonstrations illustrate simulation capabilities rather than validation on real robots or in biological experiments, and the authors acknowledge that they could not address every community request immediately.

[Source](https://deepmind.google/blog/opening-up-a-physics-simulator-for-robotics)
