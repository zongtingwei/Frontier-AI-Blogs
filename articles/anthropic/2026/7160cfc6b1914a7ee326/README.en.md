# Measuring Tactical Intelligence Targeting and Conventional Weapons Capabilities of AI Models

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-10

Anthropic's Frontier Red Team built evaluations measuring models' tactical intelligence targeting (cross-platform account correlation, photo and text geolocation) and conventional weapons development capabilities (simulated terminal guidance, payload delivery, and GPS-denied navigation software for quadcopter drones). Frontier models (Opus 5, Mythos series) performed best on simulated tasks: median photo geolocation error of 37 km, an 80% simulated strike rate against parked, conspicuous vehicles, and usable guidance, navigation, and control code. Tested Chinese open-weight models fell between Sonnet and frontier levels but also showed concerning geolocation and weapons-improvement capabilities; Anthropic's threat intelligence team reported real misuse cases in intelligence gathering and weapons development and deployed classifiers to block related requests.

## Practical use

Shows the capability gradient of AI on intelligence targeting and weapons software engineering tasks, with concrete evaluation design details (identity correlation, geolocation, drone GNC software iteration, scoring metrics). Directly relevant to model safeguard work, open-weight risk discussions, and national security policy research.

## Evidence and limitations

Evaluations use synthetic social media data and simulated environments without measuring real-world gains; weapons tests are simulation-only with no hardware; geolocation tasks include privacy-protecting constraints that may artificially cap performance. Results reflect model capabilities at publication time and are a reference capability assessment, not proof of actual attack effectiveness.

[Source](https://www.anthropic.com/research/intelligence-targeting-conventional-weapons-capabilities)
