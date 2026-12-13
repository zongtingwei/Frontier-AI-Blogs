# How Vercel built an ecosystem on the open skills standard

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

In an interview, Vercel software lead Andrew Qu describes the Deploy to Vercel skill for Claude Code and Claude Desktop, which lets users deploy work from Claude with one click and get a shareable link. He recounts the origin of the team's first internal skill (a React best-practices skill) and explains that their data science agent d0 relies on roughly 100 skills covering coding aggregations, metrics, and time-series scenarios. The interview also covers skill selection mechanics (which depend on descriptive titles, with Opus 4.8 reportedly matching intent well), the design of the skills.sh registry, how skills complement MCP and memory, and the phenomenon of non-developer authors contributing popular skills.

## Practical use

Helps teams understand how to encode internal experience with migration, debugging, and design-system workflows as skills, and how descriptive naming lets agents match the right skill; useful for developers deciding how to write or install custom Claude skills.

## Evidence and limitations

The content is a self-reported account from Vercel's side; claims of internal efficiency gains are individual experience rather than systematic evaluation. Skill installation methods, skills.sh features, and the eve framework reflect their state as described in the blog at the time, not guaranteed long-term availability.

[Source](https://claude.com/customers/vercel-qa)
