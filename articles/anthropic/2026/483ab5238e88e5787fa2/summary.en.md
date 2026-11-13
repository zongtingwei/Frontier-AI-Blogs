---
article_id: 483ab5238e88e5787fa2
source_content_hash: dc4b1a90f0cb5364b6afd618d7187ba2dd7f7dd47a68210078681f976c7bc140
source_summary_hash: 34ba3a7c292babb7351372da99b35e941cd59c35539fad3fdeda04021dd93d7e
generated_at: '2026-11-13T10:43:42+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Specifically, we ran Claude over 25 projects (in a variety of languages),
  and it discovered 493 issues.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:17+00:00'
  input_hash: 09774eed6ac674fc6751e0fff5f9047e226d55cb9cc167359a0223eaf7876fa1
---

# Using Claude to reduce the attack surface of code

The article studies using Claude to examine default configurations, configuration combinations, and prematurely reachable code, reducing unnecessary attack surface by moving authentication or configuration checks earlier. Anthropic reports 493 issues found across 25 open-source projects and, using OpenSSH as an example, a patch that reduced code reachable by unauthenticated clients in default builds by roughly a fifth; the approach combines dynamic tracing, project tests, and black-box regression checks to evaluate behavior changes after restricting code access.

## Practical use

A reference for security auditing beyond fixing vulnerabilities one by one: examining when sensitive code is reachable, whether configurations weaken protections, and supporting fixes with runtime evidence and regression validation.

## Evidence and limitations

The 493 findings are attack-surface-related issues and cannot be equated with 493 independently exploitable vulnerabilities. Reducing reachable code does not eliminate unknown vulnerabilities, and the results do not prove equal benefits for all projects or deployments.

[Source](https://www.anthropic.com/research/attack-surface-reduction)
