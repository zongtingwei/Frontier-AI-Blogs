---
article_id: 4927c43c49df6a4e2efb
source_content_hash: f4e9f0a294e193cdb43001ba8f9fa21cba7e6a66ead12c758d55f5e66bf90dca
source_summary_hash: be63b5a8c2ef9373dc41592ab1cc898ce5223795ad2f092724ce3602ad65dea0
generated_at: '2026-12-11T03:01:04+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: you can now break down usage by tags, such as client
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-11T03:01:04+00:00'
  input_hash: 889975e4764ad8d4c1fef8d07ce4c9ed96c4ed83459643c49c1581f1b510f048
---

# Cowork Usage Tags in Beta on Third-Party Clouds

The post introduced usage-tag breakdowns for organizations running Claude Desktop on a third-party cloud, using tags such as client that people enter on Cowork projects. Administrators define tags with the usageTags key in the Claude Desktop configuration, and the telemetry collector receives each project's tag values alongside its usage. They can also provide a list of selectable values and require a tag before project creation.

## Practical use

This supports usage attribution by dimensions such as client and integration of tag values into existing telemetry collection.

## Evidence and limitations

Usage tags were in beta, and the post specifically described organizations running Claude Desktop on third-party clouds.

[Source](https://claude.com/changelog/usage-tags-desktop-third-party-clouds-beta)
