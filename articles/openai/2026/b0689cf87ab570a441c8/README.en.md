# OpenAI and Cisco introduce Shirudo

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-23

OpenAI and Cisco jointly released Shirudo, an open-source runtime protection tool that uses eBPF to deploy temporary protections called shields on Linux systems, blocking exploit paths without patching or rebooting. In the official report, the team used Codex to generate a shield for the Java4Shell vulnerability—adding input checks to the Java Base64 decoder attached to a running Elasticsearch process—which rejected malicious input without service disruption in controlled testing. The tool includes cryptographic signature verification, eBPF verifier checks, and TPM hardware-level logging, with code released under the BSD 2-Clause license.

## Practical use

Useful for learning how eBPF can temporarily mitigate Linux vulnerabilities without service restarts; ops and security teams can test shield signing, loading, and verification via the official VM quickstart and Isovalent hands-on lab, or view the GitHub code to contribute.

## Evidence and limitations

The Java4Shell blocking result is vendor self-reported from controlled tests and does not demonstrate general effectiveness against all vulnerabilities or in production. Shields are only a temporary measure while waiting for permanent patches, and some capabilities (such as agent-generated protections) remain in the design stage.

[Source](https://openai.com/index/introducing-shirudo)
