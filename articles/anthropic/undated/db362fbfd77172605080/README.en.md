# Deepgram reports Claude users produce 4–10x more durable code

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

Deepgram adopted Claude Code, shared skills, and MCP across its development, research, and customer support workflows, with centralized permissions and data settings via the Enterprise plan. An internal queue analysis counted code not later replaced as durable code, finding that regular and heavy users produced durable code at roughly 4–10 times the rate of non-users, though the most frequent users also had about 9x higher code churn. The company reports that initial incident triage shrank from days to minutes, while it raised test coverage requirements for generated code and kept human sign-off on production changes.

## Practical use

Teams can reference its shared-skill reuse, read-only parallel triage, and human approval workflows, and should measure code durability, churn, and verification costs together rather than counting generated volume alone.

## Evidence and limitations

The internal observational grouping cannot rule out differences in staff ability and task mix, and the durable-code multiplier does not mean quality or reliability improved by the same factor. Faster incident triage also does not mean all issues are fixed within minutes.

[Source](https://claude.com/customers/deepgram)
