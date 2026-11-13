---
article_id: aa49f74f78ef1018611c
source_content_hash: e84541ee61afc9aebf9e0bb9037bef3181477da17cdb9c4c7de5237460e4ac29
source_summary_hash: 2f40e49c6cf0e1790c154f44512cf0a95ccf921799a21facc9bcf6beb91b1417
generated_at: '2026-11-13T10:45:41+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Work should only be split when context can be truly isolated.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:05+00:00'
  input_hash: 5811d7c7f6e24287b8596511344f6d04c08f00c8773ceb683915f6b960551415
---

# Building multi-agent systems: When and how to use them

The article advises starting with a single agent and adopting multi-agent systems only when context contamination, independently parallelizable tasks or specialization needs are clear bottlenecks, focusing on the orchestrator-and-subagent pattern. Task splitting should follow context boundaries rather than mechanically separating planning, implementation and testing of the same feature, while independent verification subagents suit black-box checks against explicit criteria. Official tests found multi-agent implementations of the same tasks typically consume 3–10x the tokens of a single-agent approach, and parallel exploration does not guarantee overall speed gains.

## Practical use

Provides concrete decision criteria for architecture choices, usable to assess whether context isolation, tool grouping and independent verification outweigh coordination costs.

## Evidence and limitations

Conclusions come mainly from the authors' practice observations without full benchmarks or statistical detail; thresholds such as tool counts are rules of thumb that will shift with model and context-management capabilities.

[Source](https://claude.com/resources/articles/building-multi-agent-systems-when-and-how-to-use-them)
