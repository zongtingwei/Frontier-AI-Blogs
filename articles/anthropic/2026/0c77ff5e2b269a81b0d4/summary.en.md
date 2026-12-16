---
article_id: 0c77ff5e2b269a81b0d4
source_content_hash: 532d99a87b3b3f3638517f9afe8618edab0134ffc6661018c980160ca291adad
source_summary_hash: 34d4f6eac5933450cb3ed64c4a66c02e3ff4a4bf02b317f70d502d427534943a
generated_at: '2026-12-16T03:47:06+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'design three electronic devices: a speakerphone, a voice-assistant
  hub, and a handheld virtual pet'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:48:14+00:00'
  input_hash: 781ed189d27ec670dcbdd415506ae3cd553f6ca226b32fa75f9e472af34124de
---

# Testing Claude on real-world electronics design

Anthropic partnered with Diode Computers to have Claude Fable 5.2 design three devices (a USB speakerphone, a voice-assistant hub, and a handheld virtual pet) with minimal prompting, covering schematics, PCB component placement and routing, 3D-printed enclosures, firmware, and a bill of materials. Diode assembled the devices per its instructions and all three prototypes ran, with the speakerphone still working after several weeks of use. The report claims major gains over earlier models in geometric reasoning and routing: 69% on Diode PCB Gym (vs 25% for Fable 5) and 83.5% on BenchCAD 2.1, plus self-directed design fixes such as reassigning chip pins, rerouting traces, and running DFM and component availability checks.

## Practical use

Shows the actual capability limits of a current Claude model across end-to-end electronics design tasks—PCB layout, routing, enclosure modeling, firmware, and manufacturing constraint checks—and provides reference benchmark scores (PCB Gym, BenchCAD 2.1).

## Evidence and limitations

The three devices are early prototypes not validated electrically, antenna-tuned, thermally tested, or certified, and not designed for mass production; Claude had no connection to test equipment or manufacturing machines, and prototypes were built and tested by Diode engineers. Results are vendor-reported from a single collaboration with a sample of only three devices, and long-term durability is unknown.

[Source](https://www.anthropic.com/research/claude-electronics-design)
