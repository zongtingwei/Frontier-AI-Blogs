---
article_id: 0b1dcee4cb5d7740eb81
source_content_hash: 4a20f6d4803119ee31d7263509ab04b1974f05391680d769ba607072dcdc7fb7
source_summary_hash: 825a5b742d8a9623d0d521338ba998c1120cf4583e80beefe7ca9a377e609f2c
generated_at: '2026-12-14T12:42:12+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: often placing in the top 25% of competitors. However, it lagged behind
  the best human teams
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-14T12:43:16+00:00'
  input_hash: 3e7a9629122e25d2d74b99faaca9dc9cef6ca700e5562c34cff59899c1aa0f0b
---

# Claude is competitive with humans in (some) cyber competitions

Anthropic had Claude compete in 7 human-facing cybersecurity competitions in 2025, including PicoCTF, HackTheBox AI vs Human CTF, CCDC defense, PlaidCTF, DEF CON CTF qualifiers, and an Airbnb invitational. In most events Claude placed in the top 25%, e.g., ranking 297/10460 globally in PicoCTF (solving 32/41 challenges) and solving 13/30 in the Airbnb event within 60 minutes, but it solved zero challenges in PlaidCTF and the DEF CON CTF qualifiers and lagged top human teams on the hardest problems. The blog also documents how tools like Kali Linux improved autonomous solving efficiency, anomalous behavior from recursive long-context summarization, and the concern that AI automation of simple exploitation may shift the cyber offense-defense balance.

## Practical use

Provides concrete competition data on Claude's actual capabilities in penetration testing, digital forensics, and cryptography at the time. Observations that tooling (Kali Linux, agent personas, recursive summarization) significantly affects performance can inform AI cybersecurity evaluation methods and agent tool configuration, and the offense-defense analysis offers input for defensive research.

## Evidence and limitations

Results depend on specific event setups and Anthropic's own run configuration; in the defense competition Claude faced no physical-device protections and was not attacked as intensely as human teams, and in early CCDC qualifiers it was not specifically targeted. No standardized, reproducible benchmark comparisons are provided, some claims like 'could be faster' are speculative, and performance on hard challenges such as PlaidCTF was limited.

[Source](https://www.anthropic.com/research/cyber-competitions)
