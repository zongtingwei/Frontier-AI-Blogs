---
article_id: 324818f1b837d9e5ce3c
source_content_hash: f25208261dda60e76a606408ed9706ea0fe24aef5762861384d94575c9dee0e8
source_summary_hash: c62c0826c5b01edbe489314ccf6e6c03e1b97be81c513a262baa034740a59884
generated_at: '2026-12-22T05:58:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: v2 is broadly similar in content and approach to the version we released
  in January 2026
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T05:59:47+00:00'
  input_hash: af1e60180588046f268c88b1c271d06bf1db4b7d80aa8661a98cdbb926b76ea5
---

# Updating Claude's constitution

Anthropic released Claude's constitution v2, which defines character and behavioral standards used in training objectives and partly in alignment training (e.g., having Claude generate learning materials about the constitution and construct examples of target behavior). v2 is substantially shorter, adds norms for multi-agent collaboration (such as refusing and reporting other agents' illegal actions and when to seek human approval), shifts from four ranked values to an interplay of 'roles' and 'character,' argues for safety priorities from a human perspective rather than model self-confidence, removes the term 'corrigibility,' and adds an 'Anthropic's views' background section.

## Practical use

Readers can learn the official changes and rationale for the constitution, including behavioral norms for autonomous multi-agent work, the role/character distinction, and the new framing of safety priorities; the constitution is released under CC0 1.0 for research or reuse, with feedback submittable via an official form.

## Evidence and limitations

The blog states v1 was released in January 2026 and that the update does not imply major changes in Claude's day-to-day behavior; it acknowledges the training process is imperfect, Claude does not always meet the constitution's vision, and practices like evaluating adherence still have substantial room for improvement. Discussions of AI moral status are background views rather than training instructions, and AI character development remains an early-stage effort.

[Source](https://www.anthropic.com/news/updating-claudes-constitution)
