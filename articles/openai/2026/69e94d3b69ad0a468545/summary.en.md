---
article_id: 69e94d3b69ad0a468545
source_content_hash: fad36f884b37f71fb41ffef3ed7a9a886403f29c1c75516f6b0fabb10d0e0ce8
source_summary_hash: f5bd4cf6d0262d3ed47476550633654f91bd5c4090cd547db891da259b384515
generated_at: '2026-11-13T10:42:07+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Writing the new ROM erases the game on that cartridge and can erase
  its saves.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:10+00:00'
  input_hash: 014719a4afaeef43c4df051aa0a3a784ea4f450ce1142c63417d26202649dff8
---

# Building a retro handheld game with Codex and ModRetro Chromatic

Using the beaver nest-building game Lodge Podge as an example, the article shows how, at the time, Codex's ModRetro Chromatic plugin generated and iterated a Game Boy Color game. The workflow covers sprite animation, background and collision maps, browser emulator playtesting, screenshot-annotated edits, and key-sequence testing, with optional manual editing in GB Studio. It also covers C and assembly development options and the preparation and installation steps for flashing the compiled ROM to a compatible cartridge and running it on Chromatic hardware.

## Practical use

It provides a complete beginner route from a natural-language idea to a playable ROM, showing how to combine visual editing, frame-by-frame checks, and hardware playtesting to iterate on a game.

## Evidence and limitations

This is a tool tutorial and does not assess the general quality or compatibility of generated games. Hardware deployment requires a compatible device, a rewritable cartridge, and developer mode; flashing erases the game on the cartridge and can erase its saves, and the installer does not perform backups.

[Source](https://developers.openai.com/blog/build-a-game-with-modretro-chromatic)
