---
article_id: 4d90b5122f8653acf8ae
source_content_hash: 362b8d739717ef6d5834fb66c06a83cef09dfca4e070126c6f90ad8f9df11280
source_summary_hash: b57eb1ae8ee2626c0029d7c1fd97257499fdf90927f0d00ce843d2b9fdc50b3e
generated_at: '2026-12-04T12:16:45+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Batch actions let a click, a type, and a screenshot come back as one
  turn
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:45+00:00'
  input_hash: 947e96286b32488682fd237465412fc5b7d74e94d32043ff9036f23818a642b5
---

# Computer use reaches general availability

The changelog introduces computer use out of beta as `computer_toolset_20260801`. Batch actions return a click, typing, and a screenshot in one turn to reduce round trips, zoom is enabled by default, and members can be configured through `configs`; earlier betas remain for existing integrations, but upgrading changes request shapes and tool handling. The new toolset supports Claude Fable 5, Mythos 5, Opus 5, Sonnet 5, and Opus 4.8 on the Claude API.

## Practical use

It can reduce interaction turns for desktop automation and provides a defined migration target with supported models.

## Evidence and limitations

Upgrading requires changes to request shapes and tool handling, and model support is limited to the versions listed.

[Source](https://claude.com/changelog/computer-use-generally-available)
