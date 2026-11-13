---
article_id: 97786632d087ad76c7fc
source_content_hash: 7e431552f1ef1f62f06ce763ef50d0e716fd30e8c71db9bd6a9e6fef7c5ad1fb
source_summary_hash: cabfddc9bce0a68bdd54984787223c16766bf2a0f5ce3089c2adb246c4de4589
generated_at: '2026-11-13T10:51:02+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We’ve implemented initial support for plugins in ChatGPT.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:10+00:00'
  input_hash: 4185293da2c269bd6b3afea7c51f5090cdf0612f6b04532f83de0191108472cf
---

# ChatGPT plugins

OpenAI described a plugins mechanism rolled out to a small ChatGPT user group at the time, letting the model access newer information, perform computations, and invoke third-party services on user request. Demonstrations included web browsing, a sandboxed Python code interpreter, and an open-source retrieval plugin developers could self-host, along with how developers describe tools via API docs and manifest files. The article also discusses risks such as prompt injection, privacy leakage, and unintended actions, and mitigations including read-only browsing, execution isolation, source display, and gradual rollout.

## Practical use

Serves as a historical case of early LLM tool-calling architecture, with references for tool description, retrieval integration, compute isolation, and user visibility design.

## Evidence and limitations

The original article explicitly notes the post is outdated and cannot indicate current product availability. Safety measures only reduce some risks, and external tools and citations do not guarantee correct output.

[Source](https://openai.com/index/chatgpt-plugins)
