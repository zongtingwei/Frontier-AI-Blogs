---
article_id: 7d972df501d01ba1f64a
source_content_hash: f7a332646b3a1be1563bd3714a0da930d4e5966513a543cb45bfe591e432cca1
source_summary_hash: f94d2b1831cf0e3cf694e29f48a0164ab5b7965550009314a51e24bccb9628ea
generated_at: '2026-11-13T10:42:56+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: For user-selected findings, it can attempt exploit verification in
  an isolated sandbox without testing production systems.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:09+00:00'
  input_hash: 444431588f383160493ed1bd7db21bfd9bef3519a441868db8c54ebd4cd02c3e
---

# GPT-6.1 Sol helps CodeRabbit strengthen security across complex codebases

CodeRabbit has made GPT-6.1 Sol the primary model for its security agent, combined with other models and security tools, extending coverage from pull request review to risk investigation of repository dependencies and related repositories. For user-selected findings, CodeRabbit Secure can attempt exploit verification in an isolated sandbox and generate fix pull requests for human approval on supported issues. The company case stresses that review runs independently of code-generation agents and that final release decisions remain with humans.

## Practical use

Gives engineering and security teams a process reference connecting cross-component investigation, sandbox verification, and fix approval, particularly for shared libraries that affect multiple repositories.

## Evidence and limitations

The coverage of thousands of repositories and organizations is company-reported, with no accuracy, false-positive, or fix-success rates provided. Exploit verification is only an attempt and is not tested in production systems.

[Source](https://openai.com/index/gpt-6-1-sol-coderabbit-code-security)
