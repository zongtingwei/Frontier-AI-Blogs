# GPT-6.1 Sol helps CodeRabbit strengthen security across complex codebases

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-26

CodeRabbit has made GPT-6.1 Sol the primary model for its security agent, combined with other models and security tools, extending coverage from pull request review to risk investigation of repository dependencies and related repositories. For user-selected findings, CodeRabbit Secure can attempt exploit verification in an isolated sandbox and generate fix pull requests for human approval on supported issues. The company case stresses that review runs independently of code-generation agents and that final release decisions remain with humans.

## Practical use

Gives engineering and security teams a process reference connecting cross-component investigation, sandbox verification, and fix approval, particularly for shared libraries that affect multiple repositories.

## Evidence and limitations

The coverage of thousands of repositories and organizations is company-reported, with no accuracy, false-positive, or fix-success rates provided. Exploit verification is only an attempt and is not tested in production systems.

[Source](https://openai.com/index/gpt-6-1-sol-coderabbit-code-security)
