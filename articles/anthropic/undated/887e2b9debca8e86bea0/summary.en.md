---
article_id: 887e2b9debca8e86bea0
source_content_hash: c7c286b36f057c6b24461bad6f0dd0cc6563f4baa6228fc6d142c2674fbc911a
source_summary_hash: 2139ccc2b2cee8c1e19e838fb119ee424854ee23e0e0af0d787e708f5ad89f1d
generated_at: '2026-12-04T02:21:55+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Cut call-center handling time by about 30% and raised client satisfaction
  by roughly 35%
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-04T02:22:49+00:00'
  input_hash: 16ed725a182e5b32a5721574d52f48535c0ece80e78811fcef531fa30b55bc6d
---

# How Capitec uses Claude to safely serve 26 million bank clients

South Africa's Capitec Bank rebuilt its systems on AWS and deployed Claude via Amazon Bedrock to access 600 Amazon Aurora PostgreSQL production databases, protected by guardrails such as read/write separation, read-only replicas, and a self-built cost-checking agent; the bank reports no AI-caused incidents to date. Its Capitec Pulse service, built on Claude Haiku and Sonnet, predicts call reasons before connection, with officially reported call-center handling time down about 30% and customer satisfaction up about 35%. On the engineering side, one engineer rebuilt online banking to employee-trial stage in four months with Claude Code, with commit volume up roughly tenfold and Claude screening each submission—about half of failing code was rejected.

## Practical use

Shows how a large bank deploys AI in production: asset-protection-first architecture (read/write separation, read-only queries, cost agent), a code review workflow, and prototype-driven collaboration replacing requirements documents—a concrete reference for AI adoption in finance.

## Evidence and limitations

The figures are self-reported results from Capitec and Anthropic case studies; efficiency and satisfaction gains are not independently verified. Dates (such as a November 2026 launch) are as stated in the case report, and implementation details depend on its AWS architecture and cannot be assumed transferable to other organizations.

[Source](https://claude.com/customers/capitec)
