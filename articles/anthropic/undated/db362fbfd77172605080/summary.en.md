---
article_id: db362fbfd77172605080
source_content_hash: c742979fc66f81349e350dbe23669fc9f895edafa8de35a9bd9c04d3f21a416b
source_summary_hash: edbc92b58ec775f35dbed66b3c1237fce4a5c23c01bb3caba825f3d21aca1e6e
generated_at: '2026-11-13T10:56:19+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: code that stayed in the codebase counted as durable.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:56:21+00:00'
  input_hash: ea877836abb8f6b0d4943e4c64076ad24427040be4ba25c6edb0e48a31ae12c7
---

# Deepgram reports Claude users produce 4–10x more durable code

Deepgram adopted Claude Code, shared skills, and MCP across its development, research, and customer support workflows, with centralized permissions and data settings via the Enterprise plan. An internal queue analysis counted code not later replaced as durable code, finding that regular and heavy users produced durable code at roughly 4–10 times the rate of non-users, though the most frequent users also had about 9x higher code churn. The company reports that initial incident triage shrank from days to minutes, while it raised test coverage requirements for generated code and kept human sign-off on production changes.

## Practical use

Teams can reference its shared-skill reuse, read-only parallel triage, and human approval workflows, and should measure code durability, churn, and verification costs together rather than counting generated volume alone.

## Evidence and limitations

The internal observational grouping cannot rule out differences in staff ability and task mix, and the durable-code multiplier does not mean quality or reliability improved by the same factor. Faster incident triage also does not mean all issues are fixed within minutes.

[Source](https://claude.com/customers/deepgram)
