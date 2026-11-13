---
article_id: 574c45e55a3d4421e5c2
source_content_hash: 666becf21acbd5d07ab528068b304ee20c57462833e51f733152a4de848feb52
source_summary_hash: 103e6541bc0582bd83b8ca8411aa56f0f8068e6e95133291b0c93e07ae777cc8
generated_at: '2026-11-13T10:51:50+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the remaining 1% required debugging against real customer data.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:03+00:00'
  input_hash: f546f9ee5436fa1c98e1a2ce8f3fc36071b7cd42c6f53528c80137457e1e591d
---

# Wiz migrates a 50,000-line codebase with Claude Code, achieving 2x performance gains

Wiz used Claude Code to migrate a 50,000-line Python PDF library to Go, unifying parsing implementations across environments and removing sandbox overhead. The team reports the migration took about twenty hours, ten each for development and testing; early in production about 1% of results still differed, then were iteratively fixed by extracting sanitized structured information. The article says the new implementation at least doubled production processing speed, and describes a subsequent fastText migration.

## Practical use

Shows concrete practices for large cross-language migrations combining boundary tests, gradual rollout, and sanitized diagnostics, useful for engineering teams handling sensitive data.

## Evidence and limitations

Time, performance, and efficiency figures are company-reported; estimates that manual migration would take two to three months and yield 20-30x improvements are estimates, not controlled benchmark results.

[Source](https://claude.com/customers/wiz)
