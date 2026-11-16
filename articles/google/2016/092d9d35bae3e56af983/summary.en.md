---
article_id: 092d9d35bae3e56af983
source_content_hash: dad69011ed10fdee9a98bfb9e30ff5afa5743e6a583f187af10c462e716056b3
source_summary_hash: 00f8962aeb928f174d16f0b66aebdf0b5f6ba3093201981dfe12435e343d3cee
generated_at: '2026-11-16T12:44:27+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we will be shutting down OAuth 1.0 (2LO) on
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:30+00:00'
  input_hash: f6ccc6a29f8a576fdb5a9c06dbbd5d152287906103e0f91690b991c84c7e7984
---

# Saying Goodbye to OAuth 1.0 (2LO)

The blog announced that Google would shut down OAuth 1.0 (2LO) on October 20, 2016, following the April 20, 2015 shutdown of 3LO, to focus support on OAuth 2.0 for its improved security and reduced complexity. The recommended migration path was OAuth 2.0 service accounts with domain-wide delegation; applications not migrated by the deadline would face outages connecting to Google, possibly including sign-in. The post distinguishes 2LO from 3LO.

## Practical use

Developers using OAuth 1.0 can confirm the deadline, impact, and recommended migration path, and ask questions on Stack Overflow under the google-oauth tag.

## Evidence and limitations

Content is a 2016 announcement about the then-current deprecation schedule; technical details should follow the official migration documentation.

[Source](https://workspaceupdates.googleblog.com/2016/04/saying-goodbye-to-oauth-10-2lo.html)
