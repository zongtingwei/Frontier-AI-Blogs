---
article_id: 65e29c30cd4014db34e0
source_content_hash: 07e2607884bd1c0d7fd72b3fd54569fbbb733a06f931b2255fdc36d29ff341ca
source_summary_hash: 3857d38f1a9d96105f4043c5aaf4083ac73f733118921ba680c396506f476285
generated_at: '2026-12-13T12:40:38+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: feedback to an agent, no matter what its purpose, typically disappears
  when the session ends
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:45:02+00:00'
  input_hash: 425b865162eae99de1c169e870d483bab1a9b4ab080d94a12406f90d56d29b3f
---

# How Warp builds self-improving agents on Claude

The post describes how Warp addresses feedback loss after agent sessions end, using a self-improvement loop built on Agent Skills. The pattern consists of an inner base skill carrying domain knowledge, an outer improver skill that runs on a schedule, and human feedback in between; the improver consolidates accumulated feedback into minimal file edits to the base skill, merged via normal PR review and inherited by later runs. Warp has applied this pattern to agents for spec writing, code review, and issue triage in open-source repos, and shares practices such as writing principles rather than rules, explaining rationale, lowering the friction of giving feedback, and keeping skills small.

## Practical use

Gives developers a directly reusable architecture—two-layer skills plus a human-review loop—for letting agents continuously absorb team feedback. It also offers concrete decision guidance on distinguishing skills from memory, reusing the improver loop, filtering bad feedback, and using verification harnesses in verifiable domains, with an open-source issue-triage example repo to reference.

## Evidence and limitations

The content is Warp's own account of its experience on Claude Platform and an official blog post; effect data (e.g., feedback volume, review scale) is company-reported and not independently evaluated, and no quantified comparisons of improvement outcomes are provided. Results will vary by task domain, feedback quality, and review process, and linked docs and example repos are subject to official availability.

[Source](https://claude.com/resources/articles/how-warp-builds-self-improving-agents-on-claude)
