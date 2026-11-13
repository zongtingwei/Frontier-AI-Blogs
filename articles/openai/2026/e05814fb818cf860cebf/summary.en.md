---
article_id: e05814fb818cf860cebf
source_content_hash: 9189395aecb424db262b064f14bc30abff0df5c0bd801596c05d433aa9866294
source_summary_hash: 3e826ea0bdc3c63d5e1786a9b45fa1f5f155b383b27def65309d6af962362f27
generated_at: '2026-11-13T10:52:27+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Terrain generation runs in Web Workers so it can prepare geometry away
  from the thread
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:10+00:00'
  input_hash: 58167ff3f98e08f99b908d7981b7b0a57a3334fbb97d11ea98b8bdd249492f5b
---

# Building games with Astra

Using the space exploration game Void Explorer as its main thread, the article describes the author's use of Astra in Codex to turn experience descriptions and concept art into a procedural universe, continuous landing, editable ship assets, and browser testing. The implementation combines multi-scale coordinates, layered terrain, background generation, and state observation, using reproducible scenes to debug visual and performance issues; two other games demonstrate water simulation and gameplay coupling. The author keeps handling playtesting and aesthetic judgment while Astra handles code investigation, asset creation, and test iteration.

## Practical use

Offers a concrete working method for complex interactive prototypes: define the experience and visual references first, then build state interfaces, reproducible scenes, and hands-on testing so that changes can be compared against evidence.

## Evidence and limitations

This is a single author's project case, not a general capability benchmark. Performance figures come from software rendering or controlled simulation and cannot be equated to hardware frame rates; the terrain uses height fields and does not support caves or overhangs.

[Source](https://developers.openai.com/blog/how-to-build-games-with-astra)
