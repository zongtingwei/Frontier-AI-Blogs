# Partnering with Mozilla to improve Firefox's security

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-06

Anthropic and Mozilla report that Claude Opus 4.6 found 22 Firefox vulnerabilities in two weeks, 14 rated high severity by Mozilla; the team scanned nearly 6,000 C++ files and filed 112 distinct reports, with most issues already fixed in Firefox 148. Separately, hundreds of exploit attempts yielded only two successes, both in environments with weakened defenses. The article recommends submitting minimal test cases, detailed proofs of concept, and candidate patches, and separately verifying vulnerability removal and functionality retention.

## Practical use

Provides a reference reporting standard for AI-assisted vulnerability research and maintainer collaboration, emphasizing reproducible evidence, patch regression checks, and coordinated disclosure.

## Evidence and limitations

112 reports don't equal 112 security vulnerabilities, and some crash cases weren't individually verified by humans; exploit success didn't cover sandbox escape, and verifier-passing patches don't remove the need for maintainer review.

[Source](https://www.anthropic.com/news/mozilla-firefox-security)
