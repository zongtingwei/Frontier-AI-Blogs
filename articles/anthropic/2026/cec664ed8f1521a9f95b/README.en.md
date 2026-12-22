# Thinking is always on in Claude Sonnet 5.6

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-21

The official changelog states that Claude Sonnet 5.6 cannot disable Thinking, a breaking change compared to Sonnet 5.5. Requests setting thinking.type to between_tools will return a 400 error, so applications should switch to adaptive—where Claude decides how much to reason—before migrating to Sonnet 5.6. Thinking is billed as output tokens, and output_config.effort can be set to a lower effort level to reduce usage.

## Practical use

Helps developers using the between_tools setting identify the breaking change and adjust API parameters before migrating to Sonnet 5.6, avoiding request errors; also explains cost control via effort levels for thinking token consumption.

## Evidence and limitations

The content is from the version's changelog and covers only Sonnet 5.6's thinking behavior and migration requirements; no quantitative data is given on the actual effects of effort levels or adaptive mode.

[Source](https://claude.com/changelog/claude-sonnet-5-6-thinking-always-on)
