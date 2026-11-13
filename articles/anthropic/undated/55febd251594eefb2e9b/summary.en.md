---
article_id: 55febd251594eefb2e9b
source_content_hash: d4856e4250129c9fbb8aa01c32e53ffcdf602303683eb30bf792ec7763b13896
source_summary_hash: 96a7735eafe8f19d93fa53227d03239dd8d9e1cd14a881ff59c61e8dbcf2e360
generated_at: '2026-11-13T10:47:26+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The migration finished in about 220 hours instead of 2,600, with active
  procedures translated 66% faster
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:22+00:00'
  input_hash: 40b6250982bfd828ff33a1282a47ae79695302a9dcdca0fc33dde20fc5751863
---

# Caylent turns months of migration work into days with Claude Agent SDK

Caylent rebuilt its Accelerate tool using the Claude Agent SDK, running agents via Amazon Bedrock inside customer AWS accounts that specialize in inventorying objects, dialect conversion, validation, and summarization, with engineers verifying edge cases and final outputs. Per the company report, the Arborgold project identified 1,850 obsolete objects out of 2,500 stored procedures, and migration effort fell from an estimated 2,600 hours to about 220 hours. Other projects also reported faster migrations and license cost savings, and the application has expanded to pre-sales assessments and cloud operations remediation.

## Practical use

Provides a concrete process reference for database modernization: first identify unused objects, then convert and validate, combining deterministic scripts, minimal tool permissions, audit logging, and human acceptance.

## Evidence and limitations

Efficiency and savings figures are self-reported customer cases without independent controls; the reduced hours are also affected by clearing out obsolete code and cannot be fully attributed to model translation ability, and the 77% database cost reduction is a projection.

[Source](https://claude.com/customers/caylent)
