# Memory for Claude Managed Agents Enters Public Beta

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-23

The blog announced that Memory for Claude Managed Agents was available in public beta, allowing agents to carry what they learned from one session into the next instead of starting from zero each time. Memory mounts onto a filesystem, and Claude reads and writes it using the same bash and code execution tools already used for agentic work. Because memories are stored as files, they can be exported, managed through the API, and controlled according to what an agent should keep.

## Practical use

This helps developers using Managed Agents at the time understand how cross-session memory works and how files and the API can be used to export, manage, and control retained agent content.

## Evidence and limitations

The original text is only a brief public-beta feature announcement and provides no memory-performance evaluation, storage limits, privacy or security details, or general-availability date.

[Source](https://claude.com/changelog/managed-agents-memory-beta)
