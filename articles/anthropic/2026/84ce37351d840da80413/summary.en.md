---
article_id: 84ce37351d840da80413
source_content_hash: 53a6efac87719aef7ce7dd31ce98f9bb945e235b707c68e48952b3f60602f132
source_summary_hash: 61df81b4e11bf2853f8981e8b50ec30b09aed1b60b0e563c570bb1bc91d5b32f
generated_at: '2026-12-04T12:16:43+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: This client toolset works inside the viewport of a browser your application
  hosts
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:43+00:00'
  input_hash: 366d7973d7eee60f897fac50a7d544e063227a92759cec1ebb9191379a9b8c1c
---

# Browser toolset reads and acts in app-hosted browsers

The changelog introduces `browser_toolset_20260801` for agents that only need the web, allowing direct page reading instead of relying on screenshots of an entire desktop. This client toolset operates within an application-hosted browser viewport, reading accessibility trees, elements, forms, and tabs, and adding element references, form input, tab management, download reporting, and opt-in file upload alongside screenshot-and-click control; Anthropic does not run the browser actions.

## Practical use

It enables web reading and interaction within an application while keeping the browser and its actions in the application's environment.

## Evidence and limitations

The toolset targets web use and requires an application-hosted browser; file upload is opt-in.

[Source](https://claude.com/changelog/browser-use-tool)
