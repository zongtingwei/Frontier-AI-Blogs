---
article_id: 5cda8fddacd5c5caa58c
source_content_hash: 8615e1386d32d7dc024d7b90e04fafcf56faaee600e70f21530aa8992e08b191
source_summary_hash: 6a4a65affd86af1a5eead42eaaeef0578bf62e384f80ca2b3546917350e826bf
generated_at: '2026-12-13T12:41:40+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we developed an agent that can efficiently identify bugs in large software
  projects
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:28+00:00'
  input_hash: 5de8776835937291770afde7a15227bb8ca7d8bf9cfe2dcf908316308b0b9c8c
---

# Finding bugs across the Python ecosystem with Claude and property-based testing

The post describes a Claude Code-based agent that infers general properties code should satisfy by reading type annotations, docstrings, function names, and comments, then writes Hypothesis property tests to find bugs. Running on 100+ popular PyPI packages, a manual spot-check of 50 of 984 reports found 56% to be valid bugs and 32% worth reporting; when ranked by a 15-point severity score, 86% of the top-scored reports were valid and 81% reportable. Multiple bugs were reported to libraries such as NumPy, aws-lambda-powertools, and tokenizers, with some patches already merged.

## Practical use

Useful for learning how to have LLMs automatically generate property tests to find logic bugs in open-source libraries; the five-step agent workflow (read code, propose properties, write tests, self-reflect, produce reports) and the false-positive triage method can be applied directly to your own testing toolchain.

## Evidence and limitations

The 56%/32%/86% figures come from small-scale manual spot-checks, not full validation of all reports. A python-dateutil case shows the agent can misjudge properties for semantically subtle code; the authors note the work targets general bugs rather than security vulnerabilities, and automated patch generation is future work.

[Source](https://www.anthropic.com/research/property-based-testing)
