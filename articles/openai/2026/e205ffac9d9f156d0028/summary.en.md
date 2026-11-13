---
article_id: e205ffac9d9f156d0028
source_content_hash: 3b5ab00522f039cc9567b0c60a949f148d7ca936958558c85a620e769976d916
source_summary_hash: 81ac4f773eeae3315e709aa8839b78d085d93c99fa027be0a290a5ad25c2a240
generated_at: '2026-11-13T10:48:47+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The JSON-RPC protocol between the client and the App Server is fully
  bidirectional.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:58+00:00'
  input_hash: cfd827f281b1927176692f5b87e75a3e19d8d5cd99ef09eba11b2f6365d3631e
---

# Unlocking the Codex harness: how we built the App Server

The article explains how the Codex App Server uses bidirectional JSON-RPC to expose a shared agent core, session persistence, authentication configuration, and tool execution to different clients. The protocol models outputs, turns, and persistent threads as Items, Turns, and Threads, supporting streaming progress, approval pauses, and reconnect/resume. The authors compare local apps, web containers, and planned terminal changes, and discuss integration trade-offs among the App Server, MCP, scriptable CLI, and SDK.

## Practical use

Suitable for developers embedding full Codex interactions, helping design event rendering, approvals, session recovery, and client-version compatibility.

## Evidence and limitations

The given text omits some code payloads and command examples, so it cannot serve as complete integration documentation. The terminal client's switch to the App Server and related remote workflows remained planned in the article.

[Source](https://openai.com/index/unlocking-the-codex-harness)
