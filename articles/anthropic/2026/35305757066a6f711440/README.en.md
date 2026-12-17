# Previewing the Model Hardware Standard

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-27

Anthropic and HHMI Janelia have released a research preview of the Model Hardware Standard (MHS), opening access to an initial group of research labs and advanced manufacturers. MHS uses standardized drivers to generate device reference files from basic read/write instructions and natural-language labels, letting AI agents discover and operate equipment such as microscopes, pipetting workstations, and robotic arms in parallel, and reducing hardware integration from weeks or months to hours or minutes while enabling around-the-clock autonomous experiments with real-time parameter adjustment. In official testing, Claude was observed tuning a laser through exploration and writing its experience into a deterministic script, and vendors including AWS, Tecan, QIAGEN, and Universal Robots are adding MHS support for their devices.

## Practical use

Helps labs and manufacturing teams assess whether to use MHS to simplify multi-device integration and autonomous experiment orchestration; developers can learn its driver mechanism, three control methods (MCP, command line, and code files), and how to request the research preview.

## Evidence and limitations

The standard is a research preview, not yet open source, and only supports hardware with programmable interfaces. Anthropic notes Claude has limitations in spatial and physical reasoning and requires expert supervision—for example, Genentech researchers had to guide Claude to recognize protein sample bubbling as a physical fault rather than a software defect—and vendor projects are mostly early explorations or plans, with results self-reported by the blog's authors and partners.

[Source](https://www.anthropic.com/news/model-hardware-standard-research-preview)
