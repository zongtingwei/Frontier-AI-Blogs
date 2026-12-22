# Piloting a speed limit on AI self-improvement

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-21

After completing training of its internal Model 8, Anthropic piloted a 14-day waiting period for new frontier models that advance the capability frontier: during it, the model could be used for safety work but not capability research, including finding compute multipliers, accelerating training, writing kernels, and building capability-oriented RL environments and data. Enforcement involved employee commitments, a small team answering over 95% of policy inquiries within 24 hours, and AI agents checking compliance. Preliminary results show 0.3% of Model 8's usage by compute went to capability research, versus roughly 12% for the previous Model 7 in its first 14 days—about a 98% reduction—with violations found being mostly minor and unintentional.

## Practical use

Offers reusable practices for labs designing internal waiting-period policies: distinguishing capability research from safety work by a task's primary goal, handling gray areas like reward hacking and code review, and organizing teams and agents to enforce rules. Anthropic also published a redacted version of the internal policy text, letting policymakers assess legislative feasibility.

## Evidence and limitations

The pilot covered one model over 14 days, with rules set and interpreted by Anthropic itself, and the design explicitly does not target deliberate circumvention. The 0.3% estimate excludes indirect effects from allowed work in areas like math and science later feeding into training; a rule tracking Model 8's outputs was withdrawn after the waiting period as hard to enforce reliably, and legislation still needs to resolve which models trigger a waiting period and how to draw the boundary between allowed and prohibited uses.

[Source](https://www.anthropic.com/news/piloting-a-speed-limit)
