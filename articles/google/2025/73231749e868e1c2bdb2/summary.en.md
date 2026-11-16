---
article_id: 73231749e868e1c2bdb2
source_content_hash: 152dccb4a16f21278d2dd2ef7144d6fd2068a08ecdae78a9493463c63a52754d
source_summary_hash: 2df5f615e846710a54f4d83af032637b9cec3dd84f64be425076e5ae066cb157
generated_at: '2026-11-16T11:07:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we have already upstreamed 72 security fixes to open source projects,
  including some as large as 4.5 million lines of code
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:07:11+00:00'
  input_hash: fcb924998ce3cf583056ac515baaa0ae8162c50c13f972ddeb3718126072ab1a
---

# Introducing CodeMender: an AI agent for code security

This blog introduces CodeMender, an AI agent built on Gemini Deep Think models that automatically pinpoints vulnerability root causes and generates security patches. Over the past six months it has upstreamed 72 security fixes to open source projects, including some as large as 4.5 million lines of code; the agent uses static/dynamic analysis, fuzzing, and SMT solvers, plus an LLM-based critique tool to verify patches cause no regressions. Examples include fixing an XML-parsing stack-management root cause and proactively rewriting libwebp with -fbounds-safety annotations to eliminate buffer overflow vulnerability classes.

## Practical use

Demonstrates how AI agents can handle both reactive patching and proactive code rewriting for security, showing concrete workflows for root-cause localization, automatic correction of errors and test failures, and functional-equivalence validation—useful reference for building automated code security tools.

## Evidence and limitations

These are early research results; currently all patches are reviewed by human researchers before being submitted upstream. The count of 72 fixes and their effectiveness are officially self-reported, and gradual expansion to all developers has not yet happened.

[Source](https://deepmind.google/blog/introducing-codemender-an-ai-agent-for-code-security)
