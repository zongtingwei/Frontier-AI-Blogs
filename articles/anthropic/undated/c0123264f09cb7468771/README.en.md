# Office Hours: Asynchronous Coding and the End of the IDE with Spotify

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

This interview describes Spotify’s use of Claude Code and its internal Honk agent for asynchronous coding. Honk runs the Claude Agent SDK in Kubernetes, can call internal tools, and performs Linux and macOS builds and simulator tests. The blog reports that 73% of Spotify’s PRs were AI-written at the time and PR frequency had risen by more than 75%; test automation, code ownership, and standardization supported automatic merging and multi-agent development, while non-engineers could build prototypes in one or two hours.

## Practical use

It offers a reference for designing agent coding platforms in large, multi-repository teams, covering tool permissions, CI and device validation, and testing before automatic merges. It also outlines ROI measurement that connects PRs, deployments, and work items to user value.

## Evidence and limitations

The figures and outcomes are company-reported claims from Spotify executives, with no controlled experiments, complete statistical methodology, or independent audit. PR volume and prototyping speed do not establish code quality, user value, or revenue gains, and the results depend on Spotify’s existing testing, standardization, and infrastructure, so they cannot be generalized directly.

[Source](https://claude.com/customers/spotify-boris-office-hours)
