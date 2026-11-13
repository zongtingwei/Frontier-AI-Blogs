---
article_id: 47fb1c35deeeb68f8c1d
source_content_hash: 5015e7f1d44a3a5aa9f69ba71a4a30e5a5abb3ff735912d1874cac33ba351436
source_summary_hash: fb16798b9377f498500912e9636e2772a6b564a80e83bf9572a63f85809b2039
generated_at: '2026-11-13T10:55:53+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: However, due to errors from reconstruction that compounded in localization
  and navigation
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:16+00:00'
  input_hash: 04dcd677493e3853e6a4f538471659895cb2a9532ff166bd545972e4e4f9ec9b
---

# Project Pilot: Can AI control a drone?

Anthropic and Andon Labs built Drone-Bench, a task where an indoor drone must find and follow a designated person, breaking the capability into reconstruction, localization, navigation, detection, and following, with a human-drone team scheme as the baseline. According to the official report, Fable 5's best runs exceeded the baseline on all subtasks except reconstruction, but on average only three subtasks passed; real-drone detection and following were solid, yet reconstruction errors compounded in localization and navigation, preventing autonomous cross-room navigation.

## Practical use

Offers a method for decomposing robotic tasks and distinguishing best-run performance from consistency, useful as a reference for evaluating embodied hardware agents and discussing the boundaries of human oversight.

## Evidence and limitations

Testing was limited to a single office layout, few people, and low-speed flight, with no outdoor or crowded scenarios covered. Passing subtasks does not equal end-to-end success or real deployment capability.

[Source](https://www.anthropic.com/research/project-pilot)
