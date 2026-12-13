# Effective Context Engineering for AI Agents

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-09-29

Anthropic frames context engineering as an evolution of prompt engineering: the goal is to use the smallest set of high-signal tokens to maximize the likelihood of the desired model behavior, because all models suffer context rot (recall degrades as context tokens accumulate). The post gives principles for writing system prompts, tool descriptions, and few-shot examples, discusses the agentic search paradigm of just-in-time retrieval, and proposes three techniques for long-horizon tasks—compaction, structured note-taking (agentic memory), and sub-agent architectures—illustrated with product practices like Claude Code and Claude playing Pokémon.

## Practical use

A directly applicable guide for building multi-turn, long-horizon agents: how to structure prompts, design low-redundancy tool sets, choose retrieval strategies, and pick between compaction, notes, or multi-agent approaches when context overflows. Its advice on tuning compaction prompts—maximize recall first, then precision—can be used directly in engineering work.

## Evidence and limitations

The content is Anthropic's engineering experience from its products (e.g., Claude Code) and customer collaborations, not systematic controlled experiments; claims like context rot cite third-party benchmark research. Specific effects vary with model capability, and the blog itself notes these techniques will continue to evolve.

[Source](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)
