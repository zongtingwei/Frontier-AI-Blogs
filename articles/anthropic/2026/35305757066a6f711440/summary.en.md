---
article_id: 35305757066a6f711440
source_content_hash: aed036405f1fb85072a3cbf8d6d5946a2e8940b27a2b3cebfb90cf6ed188b4f4
source_summary_hash: 0199f44d78492891cf01ba2fda6d2aff68c854814a456d9d13ab3977591cadc0
generated_at: '2026-12-17T05:41:14+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: MHS reduces this integration work to hours or minutes
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:42:37+00:00'
  input_hash: 8ba9847f38ed7966b10335fcdd9b8261c1575d95c22615502b4794f3cd5f9317
---

# Previewing the Model Hardware Standard

Anthropic and HHMI Janelia have released a research preview of the Model Hardware Standard (MHS), opening access to an initial group of research labs and advanced manufacturers. MHS uses standardized drivers to generate device reference files from basic read/write instructions and natural-language labels, letting AI agents discover and operate equipment such as microscopes, pipetting workstations, and robotic arms in parallel, and reducing hardware integration from weeks or months to hours or minutes while enabling around-the-clock autonomous experiments with real-time parameter adjustment. In official testing, Claude was observed tuning a laser through exploration and writing its experience into a deterministic script, and vendors including AWS, Tecan, QIAGEN, and Universal Robots are adding MHS support for their devices.

## Practical use

Helps labs and manufacturing teams assess whether to use MHS to simplify multi-device integration and autonomous experiment orchestration; developers can learn its driver mechanism, three control methods (MCP, command line, and code files), and how to request the research preview.

## Evidence and limitations

The standard is a research preview, not yet open source, and only supports hardware with programmable interfaces. Anthropic notes Claude has limitations in spatial and physical reasoning and requires expert supervision—for example, Genentech researchers had to guide Claude to recognize protein sample bubbling as a physical fault rather than a software defect—and vendor projects are mostly early explorations or plans, with results self-reported by the blog's authors and partners.

[Source](https://www.anthropic.com/news/model-hardware-standard-research-preview)
