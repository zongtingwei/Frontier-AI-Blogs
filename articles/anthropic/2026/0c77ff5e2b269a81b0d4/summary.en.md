---
article_id: 0c77ff5e2b269a81b0d4
source_content_hash: 52f02fde9cb101bd41c16ea25283f4187dc95c9863a175b5171f8a7d3d8067c1
source_summary_hash: 5c4de65b1a79f16381946a9c43cf1a67c3cc339fce3447d7077aa3c436dd96ff
generated_at: '2026-11-13T10:42:02+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'All three of these devices are still prototypes: they haven’t been
  through electrical validation'
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:18+00:00'
  input_hash: 337f9c681d4e3e4b87c93dc6332a9fae8b73434d26d3032ec3e84c4358dd3782
---

# Testing Claude on real-world electronics design

The article reports that Claude Fable 5.2, with only light prompting, designed circuits, PCBs, enclosures, and firmware for a speakerphone, a voice-assistant hub, and a handheld virtual pet; Diode engineers manufactured prototypes that ran without circuit modifications. The model showed capabilities in routing adjustments, geometric reasoning, and handling manufacturing constraints; official scores were 69% on the internal PCB Gym and 83.5% on the public BenchCAD 2.1.

## Practical use

It provides concrete cases for using models in electronics prototyping, including datasheet lookup, layout iteration, manufacturing checks, and coordinating mechanical and electrical constraints.

## Evidence and limitations

Only three early prototypes were validated, and physical fabrication and testing were done by engineers. The devices have not been through electrical validation, antenna tuning, thermal testing, or certification, were not designed for mass production, and benchmark scores cannot substitute for those engineering validations.

[Source](https://www.anthropic.com/research/claude-electronics-design)
