# DeepMind Health Plans Verifiable Data Audit

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-03-09

The blog proposes Verifiable Data Audit for DeepMind Health: every data use and its reason would be recorded in an append-only ledger, with cryptographic hashes and a tree structure enabling third-party verification, alongside planned real-time queries and anomaly alerts. It borrows properties from blockchain but relies on trusted institutions such as hospitals for verification, avoiding decentralized computation costs, and plans to use open-source Trillian. Three challenges are identified: eliminating logging blind spots, providing appropriate views for different groups, and interoperable auditing across systems.

## Practical use

It offers an architectural reference for sensitive health-data governance, connecting purpose authorization, integrity verification, real-time oversight, and FHIR interoperability in one design.

## Evidence and limitations

The article primarily describes plans rather than validated deployment results. Trustworthiness depends on capturing every data access, code and data-center audits, and hardware assurances; patient-friendly summaries and gap-free cross-system logs remained unresolved.

[Source](https://deepmind.google/blog/trust-confidence-and-verifiable-data-audit)
