---
article_id: 68550a0206a1ee14d1b1
source_content_hash: 278cba17936257c97f523e48fa2c1243d3eaf17222dabbbc53e81e49423036fb
source_summary_hash: f72cd958b9b67831ed193727d045c90d180d4a83eaee2c6728b2fa97872202a6
generated_at: '2026-11-16T11:12:45+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: The Arduino module takes the input signal voltage it receives from
  the glove
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:45+00:00'
  input_hash: 5b8a1bd48b91c97d04227eab5e57fac8e425b167b164bcdebef0282b653e14a0
---

# Building a Rock-Paper-Scissors Machine with TensorFlow

The blog describes a parent-child project using three bend sensors on a plastic glove, with Arduino converting voltage signals into three numbers and TensorFlow fitting a linear model to map them to rock, paper, or scissors. After recognizing the gesture, a Servo moves the machine hand into the winning pose; littleBits components were also used.

## Practical use

It offers a reproducible concept for teaching sensor classification and programming, showing how a simple linear model can replace hand-written gesture rules and connect recognition to mechanical control.

## Evidence and limitations

This is an individual demonstration with no reported training-data size, accuracy, or robustness across users. Reduced coding and faster calculations are general claims rather than quantified evaluation results.

[Source](https://blog.google/innovation-and-ai/products/tensorflow-lends-hand-build-rock-paper-scissors-machine)
