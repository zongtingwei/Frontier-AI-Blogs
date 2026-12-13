---
article_id: 5911f17fc08a17ea2494
source_content_hash: 55171b959652b9235b5c54af03386487ebc21f3cd48bafa51ea668241fbf61fd
source_summary_hash: c0446cc14d0a6896208a489654244b9d7657fcbde48a4cf3c800449d072c233d
generated_at: '2026-12-13T12:43:04+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: I always imagined skills as a kind of mutable knowledge
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:43+00:00'
  input_hash: b4c18b60dba37773efed11e4731dda290edf03e03855bfde54e7893edffdd171
---

# How Vercel built an ecosystem on the open skills standard

In an interview, Vercel software lead Andrew Qu describes the Deploy to Vercel skill for Claude Code and Claude Desktop, which lets users deploy work from Claude with one click and get a shareable link. He recounts the origin of the team's first internal skill (a React best-practices skill) and explains that their data science agent d0 relies on roughly 100 skills covering coding aggregations, metrics, and time-series scenarios. The interview also covers skill selection mechanics (which depend on descriptive titles, with Opus 4.8 reportedly matching intent well), the design of the skills.sh registry, how skills complement MCP and memory, and the phenomenon of non-developer authors contributing popular skills.

## Practical use

Helps teams understand how to encode internal experience with migration, debugging, and design-system workflows as skills, and how descriptive naming lets agents match the right skill; useful for developers deciding how to write or install custom Claude skills.

## Evidence and limitations

The content is a self-reported account from Vercel's side; claims of internal efficiency gains are individual experience rather than systematic evaluation. Skill installation methods, skills.sh features, and the eve framework reflect their state as described in the blog at the time, not guaranteed long-term availability.

[Source](https://claude.com/customers/vercel-qa)
