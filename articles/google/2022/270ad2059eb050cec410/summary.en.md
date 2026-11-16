---
article_id: 270ad2059eb050cec410
source_content_hash: 4b273c090afb705d8818628c53f63022f86d9efa061ec32df8a957ef98e7e996
source_summary_hash: 02be930671ef35cbfbdfd32d7692eb7b876e1ac3a82a640a76a03dcfbfc365c8
generated_at: '2026-11-16T11:12:25+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: An NPMP is a general-purpose motor control module that translates short-horizon
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:25+00:00'
  input_hash: 5c9269acc127b42583858223d6d0e800ecba2dea225897c22adf0a4dbc03c833
---

# From Motor Control to Embodied Intelligence: Reusing Biological Motion Skills with NPMP

A neural probabilistic motor primitive (NPMP) learns by imitating human or animal motion-capture data, encoding future trajectories as motor intentions that a low-level controller converts into actions. Once trained, the controller can be reused by a high-level controller. The approach enabled simulated humanoids to develop coordinated football play and, using vision, carry boxes, catch and throw balls, and complete maze tasks. Controllers trained from human and dog data were also deployed on OP3 and ANYmal B robots, enabling joystick-steered walking and natural-looking, robust ball dribbling.

## Practical use

NPMP supplies reusable motor priors for reinforcement learning, reducing unstructured trial and error while combining natural low-level movement with teamwork, visual manipulation, and longer-horizon tasks.

## Evidence and limitations

Many results were obtained in simulation, and the real-robot evidence is limited to the platforms and tasks described. More natural, stable, and efficient motion does not establish comprehensive safety across diverse environments or robots.

[Source](https://deepmind.google/blog/from-motor-control-to-embodied-intelligence)
