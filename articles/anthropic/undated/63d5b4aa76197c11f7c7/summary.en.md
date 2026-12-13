---
article_id: 63d5b4aa76197c11f7c7
source_content_hash: 254d202c59ff10db247a973073ad35e6e23ba29c57e9d908945ffa3afe0055ac
source_summary_hash: 84339bffc30064a29df1ded26342856f929a16a39c13b3c91d00b717c98ee6be
generated_at: '2026-12-13T12:43:01+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: design system generation, then unlimited on-brand prototypes in ~5
  minutes each
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:32+00:00'
  input_hash: e5c1984fe22eac231f1131f75669bf702653d6d621912328f4c5e85513171b52
---

# Bolt builds an autonomous design system agent on the Claude Agent SDK

StackBlitz describes how its vibe coding tool Bolt built a design system agent on the Claude Agent SDK. The agent aggregates a company's Storybook instances, GitHub repos, npm packages, Figma tokens, and documentation into a unified design system representation, using Claude Opus 4.7 for continuous reasoning. Design system generation averages about 53 minutes, after which each on-brand prototype takes about 5 minutes and needs only minor engineer rework before launch; the company reports over 10,000 users have uploaded design systems and the Agent SDK achieves roughly 90% cache efficiency.

## Practical use

Shows how enterprises can use Agent SDK hooks and custom subagents to build long-running autonomous workflows, and how non-engineers can produce prototypes close to production code; useful for teams building complex agents on the Agent SDK.

## Evidence and limitations

The figures come from a StackBlitz and Anthropic customer case study and are company-reported and unverified; cache efficiency and generation times are official approximations, and real results depend on the quantity and quality of each enterprise's design system sources.

[Source](https://claude.com/customers/bolt)
