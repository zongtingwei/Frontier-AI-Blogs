---
article_id: 95b4de2e9e82fce60f15
source_content_hash: 25b019af4e83f7e2dc19d3a6e630b40a26e938fac7bde020deccf523070c060e
source_summary_hash: fcb8a8ba21103ff3c1b0e4c8c48eaf87aad1c450338508518c24b6ee5ee17b21
generated_at: '2026-11-13T10:48:44+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Claude Opus 4.6 discovered 22 vulnerabilities over the course of two
  weeks.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:15+00:00'
  input_hash: b35e533e5be5e341a0874d4c1aa308ddbda5f6f0653c725f9b4c31d52fac917a
---

# Partnering with Mozilla to improve Firefox's security

Anthropic and Mozilla report that Claude Opus 4.6 found 22 Firefox vulnerabilities in two weeks, 14 rated high severity by Mozilla; the team scanned nearly 6,000 C++ files and filed 112 distinct reports, with most issues already fixed in Firefox 148. Separately, hundreds of exploit attempts yielded only two successes, both in environments with weakened defenses. The article recommends submitting minimal test cases, detailed proofs of concept, and candidate patches, and separately verifying vulnerability removal and functionality retention.

## Practical use

Provides a reference reporting standard for AI-assisted vulnerability research and maintainer collaboration, emphasizing reproducible evidence, patch regression checks, and coordinated disclosure.

## Evidence and limitations

112 reports don't equal 112 security vulnerabilities, and some crash cases weren't individually verified by humans; exploit success didn't cover sandbox escape, and verifier-passing patches don't remove the need for maintainer review.

[Source](https://www.anthropic.com/news/mozilla-firefox-security)
