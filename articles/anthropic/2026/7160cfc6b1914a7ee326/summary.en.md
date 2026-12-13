---
article_id: 7160cfc6b1914a7ee326
source_content_hash: 31804a03d9987f2dfcd25c8be4c60bd8606da74b868800d7b4e9b3b298eba5f3
source_summary_hash: e16619a2ffdf030452313045751a5767cbf4dd90f680b120296487930a4ffd26
generated_at: '2026-12-13T12:40:36+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: tactical intelligence targeting (like finding where people are based
  on fragmentary information)
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:24+00:00'
  input_hash: 88ae3097566370fe030fd59661db0e8aa416260fa50c29443db134eb36dc3238
---

# Measuring Tactical Intelligence Targeting and Conventional Weapons Capabilities of AI Models

Anthropic's Frontier Red Team built evaluations measuring models' tactical intelligence targeting (cross-platform account correlation, photo and text geolocation) and conventional weapons development capabilities (simulated terminal guidance, payload delivery, and GPS-denied navigation software for quadcopter drones). Frontier models (Opus 5, Mythos series) performed best on simulated tasks: median photo geolocation error of 37 km, an 80% simulated strike rate against parked, conspicuous vehicles, and usable guidance, navigation, and control code. Tested Chinese open-weight models fell between Sonnet and frontier levels but also showed concerning geolocation and weapons-improvement capabilities; Anthropic's threat intelligence team reported real misuse cases in intelligence gathering and weapons development and deployed classifiers to block related requests.

## Practical use

Shows the capability gradient of AI on intelligence targeting and weapons software engineering tasks, with concrete evaluation design details (identity correlation, geolocation, drone GNC software iteration, scoring metrics). Directly relevant to model safeguard work, open-weight risk discussions, and national security policy research.

## Evidence and limitations

Evaluations use synthetic social media data and simulated environments without measuring real-world gains; weapons tests are simulation-only with no hardware; geolocation tasks include privacy-protecting constraints that may artificially cap performance. Results reflect model capabilities at publication time and are a reference capability assessment, not proof of actual attack effectiveness.

[Source](https://www.anthropic.com/research/intelligence-targeting-conventional-weapons-capabilities)
