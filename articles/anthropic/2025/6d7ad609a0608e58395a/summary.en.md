---
article_id: 6d7ad609a0608e58395a
source_content_hash: 09da3ca6f4f38980bafab096ebc32b6b47ef9b225083cf6342125a3df62e6788
source_summary_hash: 06ca0bcf041024432d96e37669b941eeb14252a02a7a1ddcb843068310cd91ac
generated_at: '2026-12-13T12:41:59+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: find the smallest set of high-signal tokens that maximize the likelihood
  of your desired outcome
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:20+00:00'
  input_hash: a3cbd08c0d10519efc4f6d98c359c3f41339d02b4c7a3e03518009d0ac058621
---

# Effective Context Engineering for AI Agents

Anthropic frames context engineering as an evolution of prompt engineering: the goal is to use the smallest set of high-signal tokens to maximize the likelihood of the desired model behavior, because all models suffer context rot (recall degrades as context tokens accumulate). The post gives principles for writing system prompts, tool descriptions, and few-shot examples, discusses the agentic search paradigm of just-in-time retrieval, and proposes three techniques for long-horizon tasks—compaction, structured note-taking (agentic memory), and sub-agent architectures—illustrated with product practices like Claude Code and Claude playing Pokémon.

## Practical use

A directly applicable guide for building multi-turn, long-horizon agents: how to structure prompts, design low-redundancy tool sets, choose retrieval strategies, and pick between compaction, notes, or multi-agent approaches when context overflows. Its advice on tuning compaction prompts—maximize recall first, then precision—can be used directly in engineering work.

## Evidence and limitations

The content is Anthropic's engineering experience from its products (e.g., Claude Code) and customer collaborations, not systematic controlled experiments; claims like context rot cite third-party benchmark research. Specific effects vary with model capability, and the blog itself notes these techniques will continue to evolve.

[Source](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)
