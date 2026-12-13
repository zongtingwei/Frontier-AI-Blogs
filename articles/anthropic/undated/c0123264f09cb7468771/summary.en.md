---
article_id: c0123264f09cb7468771
source_content_hash: be616cd9ef3641ab0b47d50951cd7ddf267b4b96cad623b72633cfcd21cf98ec
source_summary_hash: a55e0095965f7b72330bb6aa83176bfe718d76122c51b6ff1cefdd523db0b5e1
generated_at: '2026-12-13T12:47:52+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: the Claude Agent SDK running in a Kubernetes pod
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-13T12:48:37+00:00'
  input_hash: e2a858e597079a26667e7a470727d00c423ea34d2c2914cd58fa7b2b656b0b9f
---

# Office Hours: Asynchronous Coding and the End of the IDE with Spotify

This interview describes Spotify’s use of Claude Code and its internal Honk agent for asynchronous coding. Honk runs the Claude Agent SDK in Kubernetes, can call internal tools, and performs Linux and macOS builds and simulator tests. The blog reports that 73% of Spotify’s PRs were AI-written at the time and PR frequency had risen by more than 75%; test automation, code ownership, and standardization supported automatic merging and multi-agent development, while non-engineers could build prototypes in one or two hours.

## Practical use

It offers a reference for designing agent coding platforms in large, multi-repository teams, covering tool permissions, CI and device validation, and testing before automatic merges. It also outlines ROI measurement that connects PRs, deployments, and work items to user value.

## Evidence and limitations

The figures and outcomes are company-reported claims from Spotify executives, with no controlled experiments, complete statistical methodology, or independent audit. PR volume and prototyping speed do not establish code quality, user value, or revenue gains, and the results depend on Spotify’s existing testing, standardization, and infrastructure, so they cannot be generalized directly.

[Source](https://claude.com/customers/spotify-boris-office-hours)
