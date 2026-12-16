# Testing Claude on real-world electronics design

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-09

Anthropic partnered with Diode Computers to have Claude Fable 5.2 design three devices (a USB speakerphone, a voice-assistant hub, and a handheld virtual pet) with minimal prompting, covering schematics, PCB component placement and routing, 3D-printed enclosures, firmware, and a bill of materials. Diode assembled the devices per its instructions and all three prototypes ran, with the speakerphone still working after several weeks of use. The report claims major gains over earlier models in geometric reasoning and routing: 69% on Diode PCB Gym (vs 25% for Fable 5) and 83.5% on BenchCAD 2.1, plus self-directed design fixes such as reassigning chip pins, rerouting traces, and running DFM and component availability checks.

## Practical use

Shows the actual capability limits of a current Claude model across end-to-end electronics design tasks—PCB layout, routing, enclosure modeling, firmware, and manufacturing constraint checks—and provides reference benchmark scores (PCB Gym, BenchCAD 2.1).

## Evidence and limitations

The three devices are early prototypes not validated electrically, antenna-tuned, thermally tested, or certified, and not designed for mass production; Claude had no connection to test equipment or manufacturing machines, and prototypes were built and tested by Diode engineers. Results are vendor-reported from a single collaboration with a sample of only three devices, and long-term durability is unknown.

[Source](https://www.anthropic.com/research/claude-electronics-design)
