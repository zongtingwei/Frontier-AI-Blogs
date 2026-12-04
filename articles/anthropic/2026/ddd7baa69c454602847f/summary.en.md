---
article_id: ddd7baa69c454602847f
source_content_hash: 3907826bca4bd7a6b477527d5cd51bc412e92847383ea5d98ec09c744565e390
source_summary_hash: 88df8bf0855af06033c1d91d6dc1efb9a9d97073ae184a5823154156ffc9fc04
generated_at: '2026-12-04T12:15:48+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Sandboxed commands on Linux can now create user namespaces when you
  set
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:48+00:00'
  input_hash: 0376b2124b3540719a28db6385adb267804d16f0b4a0e56f8d428d76674cce98
---

# Chromium User Namespaces in the Claude Code Linux Sandbox

The blog states that on Linux, setting `sandbox.allowNestedUserNamespaces` to `true` allows sandboxed commands to create user namespaces. This enables tools such as Chromium that require them, letting browser testing retain the sandbox configuration. The tradeoff is that code from a sandboxed command may end up running outside the sandbox, so none of its restrictions should be relied upon while the option is enabled; it should be turned on only where needed.

## Practical use

It provides a concrete Linux browser-testing setting and clearly identifies when the sandbox must not be treated as a security boundary.

## Evidence and limitations

The feature materially weakens the sandbox boundary; supported distributions, compatibility scope, and security test results are not provided.

[Source](https://claude.com/changelog/claude-code-sandbox-user-namespaces)
