---
article_id: 277870ffc8d71544c046
source_content_hash: f1c03051900e9850022565b6b76892c6e59ea266ee0aaa8faa77e5be9c050127
source_summary_hash: 48b6be0fe00aebe7de41949268418e77cf3be8b02824639b5dcdd6d35137495b
generated_at: '2026-11-13T10:41:09+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Pando reuses packfiles (Git’s format for compressing multiple objects
  together) across fetches
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:54+00:00'
  input_hash: 3a089fb71acb931cbeeb3d81ac0516e16d95023224078311878da73fce06cea8
---

# Scaling Git at OpenAI

The article describes Pando, the Git backend OpenAI built for agentic parallel development: it coordinates writes independently per branch, stores immutable packfiles in object storage, and scales read throughput through file reuse, regional caching, and background merges. The system preserves Git protocol and client compatibility but gives up unified point-in-time snapshots of repository-wide references. OpenAI reports it cut median push latency by nearly 80% in its internal monorepo, which moves nearly a petabyte of Git data per day.

## Practical use

Offers a concrete reference for large-repository infrastructure design, showing how consistency trade-offs, cache reuse, and layered merging can ease multi-agent concurrent read/write bottlenecks.

## Evidence and limitations

The performance figures come from OpenAI's internal deployment, with some comparisons to other architectures done via simulation. Cross-branch reads are not guaranteed a single point-in-time view, reused files can add redundant transfer, and the gains depend on workload.

[Source](https://openai.com/index/scaling-git-at-openai)
