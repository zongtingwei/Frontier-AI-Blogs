---
article_id: 03060438f61f4d160cb8
source_content_hash: 4c4e9f417b25eb59b22295eb1cf21885428819ff2dff250c61b48ac5e140e422
source_summary_hash: 1b53cc8b87ee7c8e39f571b2ebfbd4ab59e3439cc7df257db6e34c695cb3f566
generated_at: '2026-11-16T12:52:09+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We’re now extending the reach of this setting and making it applicable
  in domains that federate to another Identity Provider
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:52:09+00:00'
  input_hash: 504d5248fba43479e1be2a4f5fdd6ef42c1acd88fd00cafb6e94ff8fe7740198
---

# Session Length Controls Extended to Domains Using SAML

The blog extended Google service web-session duration controls to G Suite Business, Enterprise, and Education domains federated to another identity provider through SAML. On May 7, 2018, Google planned to remove session-based cookies for these domains; organizations needing the old browser-close behavior could configure browsers to delete local data on exit or deploy Chrome ephemeral mode.

## Practical use

Administrators could replace inconsistent transient-cookie behavior with explicit session durations and set policies for organizational workflows.

## Evidence and limitations

The controls applied to desktop web sessions and some mobile browser sessions, but not native mobile apps such as Gmail for Android and iOS. The feature was limited to Business, Enterprise, and Education editions.

[Source](https://workspaceupdates.googleblog.com/2018/04/session-length-controls-saml-domains.html)
