---
article_id: fed198f10f4df35b5cc4
source_content_hash: da04e95384c9d6e2474c04b6a6ffbca75514db55841069ddce06c0b64f0b099f
source_summary_hash: 3a22a692a68c9e013c4e3172b971c44e89356cdcf004ae589f93903ade3f9228
generated_at: '2026-11-13T10:49:24+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Aardvark continuously analyzes source code repositories to identify
  vulnerabilities, assess exploitability, prioritize severity, and propose targeted
  patches.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:00+00:00'
  input_hash: 81cfce1b3cc0f31d9397aa91d2a0296f7e37ed5ef7e8df57dd2da65ba28b43ea
---

# Introducing Aardvark: OpenAI's agentic security researcher

Aardvark, a GPT-5-driven tool then in private beta, assists vulnerability discovery and fixing through repository threat modeling, commit scanning, sandboxed validation, and Codex patch suggestions. Official reports state it identified 92% of known and artificially inserted vulnerabilities on a specific benchmark of repositories, with ten CVEs issued for open-source findings; a later page update notes that in March 2026 the tool was renamed Codex Security and launched as a research preview.

## Practical use

Security teams can use it as a reference for continuous vulnerability analysis workflows, especially the design combining exploitability validation, patch suggestions, and human review.

## Evidence and limitations

The 92% figure is a detection result on a specific benchmark without full sample composition or false-positive rates, and cannot be extrapolated to all repositories. CVE numbers also do not indicate the severity of all findings or the effectiveness of fixes.

[Source](https://openai.com/index/introducing-aardvark)
