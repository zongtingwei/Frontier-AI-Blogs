---
article_id: 823aee61729ce1299fec
source_content_hash: 7bcb62f0f370aff563c1e92a4f9e9bd4dff8dd1d4dd56a12f8f501acf17aa7a1
source_summary_hash: 775f94a55d00c77e5232b8b25b8b1722025ee63703b1f2adf7d836ec73f0005c
generated_at: '2026-11-13T10:47:42+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Across 18 recent Firefox security patches, Claude Mythos Preview, our
  most capable model
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:20+00:00'
  input_hash: 42a34342b25ee4113afc1952930a81995c15f58cf4708368d34d887aad1a5eb2
---

# Measuring LLMs' impact on N-day exploits

The study evaluates whether models can develop exploits for disclosed vulnerabilities based on public patches, distinguishing crash-triggering proofs of concept from actual code execution or privilege escalation. Officially reported, Claude Mythos Preview completed code-execution exploits for 8 of 18 Firefox engine patches and full chains to SYSTEM privileges for 8 of 21 Windows kernel vulnerabilities; the authors conclude the patch deployment window faces greater pressure and recommend faster updates and reducing vulnerability sources.

## Practical use

Gives defense teams an experimental reference for rethinking patch prioritization and deployment delays, and demonstrates a method using pre/post-patch comparisons and independent execution verification to distinguish crashes from valid exploits.

## Evidence and limitations

This is a controlled evaluation: Firefox used standalone jsshell and Windows a designated VM, with safety guards disabled for public model tests. Results do not cover target discovery, delivery, or detection evasion, and cannot be equated to real attack activity or success rates across all software.

[Source](https://www.anthropic.com/research/n-days)
