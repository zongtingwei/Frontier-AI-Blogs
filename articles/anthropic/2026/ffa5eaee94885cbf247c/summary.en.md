---
article_id: ffa5eaee94885cbf247c
source_content_hash: 87a292121af7c411a021fa32566d8c0a1bf2567a3a325a39c5584c3094412628
source_summary_hash: 9e8b2a0492bce7b1f0d15a101a9d6b50d62805e0e2f53aeb03c0b54691c49b0b
generated_at: '2026-12-04T12:17:07+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: The SDK runs the tool loop, applies the URL and file
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:07+00:00'
  input_hash: 81d51d9559596b4659cda3d3dfecde60b78a35bc04efb77c57041d98566e40c0
---

# Python and TypeScript SDKs Run Tool Loops for Browser and Computer Use

The blog introduces beta classes in the Python and TypeScript SDKs for the browser use tool and the computer use tool, respectively. Developers subclass the relevant class and add one method for each tool that drives their own browser or desktop automation; the SDK runs the tool loop, applies the browser URL and file policies they set, and calls their approval callback.

## Practical use

This reduces repetitive tool-loop orchestration code and lets developers focus on environment-specific automation methods and approval integration.

## Evidence and limitations

The classes were in beta and applied only to projects built on these two tools. Developers still had to implement the browser or desktop automation methods themselves, and the blog provides no performance or compatibility evaluation.

[Source](https://claude.com/changelog/sdk-browser-computer-use-classes)
