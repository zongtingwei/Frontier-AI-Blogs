# Gemini Deep Research API Access and Deep Search Evaluation

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-12-11

The blog introduced Gemini Deep Research through the Interactions API, using Gemini 3 Pro as its reasoning core to repeatedly plan, search, read, and fill information gaps, with support for combining uploaded files and web content, granular citations, and JSON outputs. Google reported scores of 46.4%, 66.1%, and 59.2% on the full HLE set, DeepSearchQA, and BrowseComp, respectively. The accompanying open-source DeepSearchQA benchmark contains 900 handcrafted tasks across 17 fields, assessing answer comprehensiveness, precision, and retrieval recall.

## Practical use

It provides a reference for designing research report workflows that combine internal files with public web content, and for building evaluations of multistep retrieval and answer comprehensiveness using DeepSearchQA.

## Evidence and limitations

The scores were reported by Google; the pass@8 versus pass@1 comparison for verification across multiple trajectories used only a 200-prompt subset. Financial and biotechnology examples describe early feedback and preliminary research applications, not drug safety, wet-lab, or clinical validation. Native charts, MCP support, and Vertex AI access were still future plans at the time.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/deep-research-agent-gemini-api)
