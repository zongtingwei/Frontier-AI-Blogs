# Gemini's Five-Layer Defense-in-Depth Architecture for Agents

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-17

Using an investigation into an unexpected $389 electricity bill, the blog explains five layers of Gemini agent protection: hardware-isolated microVMs, prompt-injection defenses covering incoming content, model behavior and outbound links, Policy Guardian checks on commands and files, real-time Action Safety Agent review of consequential actions, and user takeover for sensitive steps such as sign-in. Google says pre-launch red teams planted hidden injections in documents, emails and web pages to test data leakage, confirmation bypasses and sandbox abuse, then converted findings into continuously running automated tests.

## Practical use

The article maps concrete controls to agent execution isolation, untrusted-content handling, code execution, external actions and human handoff, and provides realistic scenarios for red-team exercises and continuous regression testing.

## Evidence and limitations

This is Google's description of its architecture and intended behavior, not independent security certification. It explicitly acknowledges that no detector catches every injection attempt, requiring deterministic outbound-link rules, confirmations and layered fallback controls. Red-team testing and ongoing reviews do not establish that all new capabilities or edge-case attacks are blocked.

[Source](https://blog.google/security/how-geminis-defense-in-depth-approach-works)
