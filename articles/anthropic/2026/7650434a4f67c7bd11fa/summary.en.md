---
article_id: 7650434a4f67c7bd11fa
source_content_hash: f371dc88f4b909185c362e9d215f6d92b2988ff317bb95864b84cfc1a83221a3
source_summary_hash: a6d371eba85a17879b9b61dbc98bc839cb47cbaa3d4862cc09cc82bd493fc0e9
generated_at: '2026-12-04T12:16:54+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: describe agents, environments, skills, memory stores, and deployments
  in files in
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:54+00:00'
  input_hash: ff2b9278aef199b327cd28ac11b9d85b8e081ea052288735807eb87a6b61309c
---

# Manage agents as code with ant apply

Version 1.30.0 of the `ant` CLI introduced `ant apply`, allowing agents, environments, skills, memory stores, and deployments to be described in repository files. Users run the command and approve the printed plan, bringing agent changes into the same review process as code. Committing the generated `claude-lock.json` lockfile makes later local or CI runs update the same resources instead of creating new ones.

## Practical use

It supports version-controlled agent configuration, code review, and CI workflows while reducing duplicate resource creation across execution environments.

## Evidence and limitations

The announcement provides no file syntax, complete configuration examples, migration steps, or error-recovery guidance.

[Source](https://claude.com/changelog/ant-apply)
