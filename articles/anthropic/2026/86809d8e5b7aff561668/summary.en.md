---
article_id: 86809d8e5b7aff561668
source_content_hash: bb87afebf3a2fed2d2aaa6aa41e5807e0fa6fab99cfb0e13ce98ea154aac5c0d
source_summary_hash: 15778b2ec64700aef6f8d65f75fc72376c500713a76498292b1c5bc96f86e820
generated_at: '2026-12-04T12:16:02+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Designs and decks can't be shared with other users inside Claude
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:02+00:00'
  input_hash: 54ca2bd91cdfc5999619749f98094004da0aa1f22ac1aefb50fbe6bf2e03b7df
---

# Design and Slides Beta in Claude Desktop with Third-party Providers

The blog reports that when Claude Desktop runs through a configured provider, such as Amazon Bedrock, Google Cloud, Microsoft Foundry, or a compatible self-operated gateway, users can request a design such as a wireframe or a slide deck and edit the result directly in the artifact. Users can start from the Artifacts page or with /design or /slides, and Claude can also choose either type itself. Version 5.11492.0 or later can follow a design system added locally or published by an admin as a plugin.

## Practical use

This supports generating and editing designs and presentations through a selected model provider, following an established design system, and choosing an appropriate export format.

## Evidence and limitations

The features are off by default; an admin must enable Artifacts and then Design, Slides, or both. Designs and decks cannot be shared with other users inside Claude. Designs export to HTML, PDF, and PNG, while decks export to PowerPoint, PDF, and HTML.

[Source](https://claude.com/changelog/design-and-slides-in-claude-desktop-beta)
