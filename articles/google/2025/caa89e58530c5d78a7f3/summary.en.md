---
article_id: caa89e58530c5d78a7f3
source_content_hash: 67cff626c1fa32382be34109730a85aaba33f65bca5e6f902f9761ab2d8afb07
source_summary_hash: 5ef7baf59f8323a9414af4af18cc03d7971826de78f6663341eeaf3912d5c485
generated_at: '2026-11-16T11:21:35+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: it formulates queries, reads results, identifies knowledge gaps, and
  searches again.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:35+00:00'
  input_hash: 13ca9280443e76814538a762ef6042c5e615976808ab4f5f03f703fa651cb477
---

# Gemini Deep Research API Access and Deep Search Evaluation

The blog introduced Gemini Deep Research through the Interactions API, using Gemini 3 Pro as its reasoning core to repeatedly plan, search, read, and fill information gaps, with support for combining uploaded files and web content, granular citations, and JSON outputs. Google reported scores of 46.4%, 66.1%, and 59.2% on the full HLE set, DeepSearchQA, and BrowseComp, respectively. The accompanying open-source DeepSearchQA benchmark contains 900 handcrafted tasks across 17 fields, assessing answer comprehensiveness, precision, and retrieval recall.

## Practical use

It provides a reference for designing research report workflows that combine internal files with public web content, and for building evaluations of multistep retrieval and answer comprehensiveness using DeepSearchQA.

## Evidence and limitations

The scores were reported by Google; the pass@8 versus pass@1 comparison for verification across multiple trajectories used only a 200-prompt subset. Financial and biotechnology examples describe early feedback and preliminary research applications, not drug safety, wet-lab, or clinical validation. Native charts, MCP support, and Vertex AI access were still future plans at the time.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/deep-research-agent-gemini-api)
