---
article_id: ff44501d216cdf266561
source_content_hash: 91307e4d195d3b27ce6b6c50c2111acbb04be36bb929228d6b5ddd85e561dc88
source_summary_hash: 2d58e63619744fad603f13d384164defa32e41c6533701537cab5cc8e74a3d32
generated_at: '2026-12-13T12:40:19+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: In May 2026, Anthropic averaged around 2,500 code changes merged per
  day
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:29+00:00'
  input_hash: d4812255ae90a196e9a3ea7523c426f23f69f51e8c6b11c98d7aa1e652fdc948
---

# Redesigning source control at Anthropic

Anthropic reports that Claude-driven automated coding raised daily merged code changes from about 2,500 to over 30,000, which git mirroring and snapshot solutions could not support. Over five months, a seven-person team migrated the monorepo (nearly 100 GB of main-branch history, tens of millions of checkouts per day) to Scion, a purpose-built centralized version control system, plus the Antique code review tool and related components. Scion is designed around always-on clients, server-side centralized commit and merge handling, and on-demand sparse/virtualized checkouts, achieving over 99% server cache hit rate, 200x smaller infrastructure CPU and memory footprint than the prior git mirror architecture, CI checkout speedups of two orders of magnitude, and 25% CPU capacity savings.

## Practical use

Provides a concrete case study and design principles (server-side query APIs, sparse and virtualized checkouts, lock-free incremental commits) for assessing how large-scale agent coding stresses version control and CI infrastructure, plus suggestions for improving git server-side architecture without abandoning the git model.

## Evidence and limitations

Anthropic states Scion is not suitable as a general git replacement, and its highly customized companion components cannot be offered externally. Efficiency and performance figures are company-reported and based on Anthropic's unique workload and Claude usage, so other organizations cannot easily replicate them.

[Source](https://www.anthropic.com/research/redesigning-source-control)
