---
article_id: 5911f17fc08a17ea2494
source_content_hash: 05700763d8ee9750bed800731cfbd6ca3aa4cfc908b22a76208d5a0817a152c6
source_summary_hash: d9ca1fda728432d1c7fd6b691292515e334c30056ac9147c346d147c936ddafe
generated_at: '2026-11-13T10:51:50+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Every scenario it handles is now encoded as a skill, because once we’ve
  done something accurately
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:03+00:00'
  input_hash: 4ad805f1d7e4632c9e4d79bbf12fc40b4c0eb3cb3b2d1bbb219e1b549be1e920
---

# How Vercel built an ecosystem on the open skills standard

The interview covers Vercel's skills.sh, built on the open Skills specification, letting developers discover, install, and modify local skills, plus deployable skills that shorten the path from work in Claude to shareable apps. Andrew Qu shares how internal processes for migrations, debugging, design standards, and data analysis were encoded as skills, with a data science agent using about 100 skills. It also discusses clear naming, composition with MCP and subagents, and letting non-developers contribute domain knowledge.

## Practical use

Gives teams a concrete starting point for accumulating reusable processes: pick tasks that recur and are already verified, use clear titles and descriptions for matching, then adjust installed skills to the local codebase.

## Evidence and limitations

Efficiency gains are the interviewee's experiential judgment with no quantitative controls; the roughly 100 skills without obvious selection conflicts reflect a single team's practice, and the ecosystem and framework's future direction was outlook at the time.

[Source](https://claude.com/customers/vercel-qa)
