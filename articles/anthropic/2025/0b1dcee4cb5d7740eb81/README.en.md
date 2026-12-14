# Claude is competitive with humans in (some) cyber competitions

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-08-09

Anthropic had Claude compete in 7 human-facing cybersecurity competitions in 2025, including PicoCTF, HackTheBox AI vs Human CTF, CCDC defense, PlaidCTF, DEF CON CTF qualifiers, and an Airbnb invitational. In most events Claude placed in the top 25%, e.g., ranking 297/10460 globally in PicoCTF (solving 32/41 challenges) and solving 13/30 in the Airbnb event within 60 minutes, but it solved zero challenges in PlaidCTF and the DEF CON CTF qualifiers and lagged top human teams on the hardest problems. The blog also documents how tools like Kali Linux improved autonomous solving efficiency, anomalous behavior from recursive long-context summarization, and the concern that AI automation of simple exploitation may shift the cyber offense-defense balance.

## Practical use

Provides concrete competition data on Claude's actual capabilities in penetration testing, digital forensics, and cryptography at the time. Observations that tooling (Kali Linux, agent personas, recursive summarization) significantly affects performance can inform AI cybersecurity evaluation methods and agent tool configuration, and the offense-defense analysis offers input for defensive research.

## Evidence and limitations

Results depend on specific event setups and Anthropic's own run configuration; in the defense competition Claude faced no physical-device protections and was not attacked as intensely as human teams, and in early CCDC qualifiers it was not specifically targeted. No standardized, reproducible benchmark comparisons are provided, some claims like 'could be faster' are speculative, and performance on hard challenges such as PlaidCTF was limited.

[Source](https://www.anthropic.com/research/cyber-competitions)
