# Project Pilot: Can AI control a drone?

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-24

Anthropic and Andon Labs built Drone-Bench, a task where an indoor drone must find and follow a designated person, breaking the capability into reconstruction, localization, navigation, detection, and following, with a human-drone team scheme as the baseline. According to the official report, Fable 5's best runs exceeded the baseline on all subtasks except reconstruction, but on average only three subtasks passed; real-drone detection and following were solid, yet reconstruction errors compounded in localization and navigation, preventing autonomous cross-room navigation.

## Practical use

Offers a method for decomposing robotic tasks and distinguishing best-run performance from consistency, useful as a reference for evaluating embodied hardware agents and discussing the boundaries of human oversight.

## Evidence and limitations

Testing was limited to a single office layout, few people, and low-speed flight, with no outdoor or crowded scenarios covered. Passing subtasks does not equal end-to-end success or real deployment capability.

[Source](https://www.anthropic.com/research/project-pilot)
