---
article_id: 329d2b046e0b85f79ce8
source_content_hash: 94dd600ac4e349807c4428813143f2d1eaa813982b6edc0ba3591f4417f9d9bb
source_summary_hash: abda3b03fa419b57746823bc36c52706cb299d01a6e2adc86bb3f0cf87409529
generated_at: '2026-11-13T10:42:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The team took 28.7 hours, used one-third as many output tokens
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:12+00:00'
  input_hash: f8f578bde9240cc688c68fa3a21448aa1640caa68acfecced622f3fa89666a1a
---

# Safely scaling multi-agent teams with Claude Fable 5.2

Anthropic reports that in an exploratory experiment, 1,000 agents running an early Claude Fable 5.2 reproduced the formalized proof of Fermat's Last Theorem in 28.7 hours using Git, shared databases, and Lean tools. The agents self-organized task allocation and recursive decomposition, using about one-third as many output tokens and producing a proof about one-seventh as long as prior work; the run used isolated environments, real-time action checks, and offline monitoring.

## Practical use

Provides design references for large-scale agent collaboration covering shared state management, dynamic task decomposition, isolated run environments, and layered monitoring.

## Evidence and limitations

The experiment was given 60 propositions, proof-route hints, and 47 proven lemmas up front rather than discovering the proof from scratch; the run used only action monitoring, with chain-of-thought monitoring added later, and a single constrained experiment cannot prove general collaborative capability or absolute safety.

[Source](https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2)
