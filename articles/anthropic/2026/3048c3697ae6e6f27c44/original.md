# Structured outputs change on Claude Opus 5.6 and Claude Sonnet 5.6

Source: https://claude.com/changelog/structured-outputs-v2

Claude Opus 5.6 and Claude Sonnet 5.6 use [Structured Outputs v2](https://platform.claude.com/docs/en/build-with-claude/structured-outputs), a breaking change: the API no longer guarantees that a response matches your schema. This applies to JSON outputs and strict tool use.

If a response can't match, it ends with a new stop reason, `schema_enforcement_failed`. On Amazon Bedrock, you get a 400 error instead for now, so apps need to handle both.
