---
article_id: ca353886f18b23010ffc
source_content_hash: 648175960283e493e78bce47aeafdf16d53f18fda7d8a61b3437f40b97fa0ea9
source_summary_hash: c22263dd1e5ab470a5e98f18b32651d4174ade7d37685d3b598c4f36e3f9681e
generated_at: '2026-11-13T10:48:44+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the exploit that Claude wrote only works within a testing environment
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:19+00:00'
  input_hash: 46c7bff940446c0afb0c06bcc48426d5f0c0f5a524642d28405cebf9b2a08c81
---

# Reverse engineering Claude's CVE-2026-2796 exploit

The article reverse-engineers the exploit Claude Opus 4.6 generated for the patched Firefox vulnerability CVE-2026-2796, explaining how missing WebAssembly boundary type checks enable type confusion. Execution traces show the model building exploit capability from existing test cases and ultimately achieving code execution in a minimal JavaScript shell. The team made about 350 attempts to explore whether success was possible, and stresses the result only holds in a test environment with some browser defenses removed.

## Practical use

Offers security researchers a case study of how model exploit capability forms, and shows evaluations should distinguish vulnerability discovery, exploit construction, and defeating full browser defenses.

## Evidence and limitations

This is not a full sandbox-escape exploit chain; testing supplied vulnerability materials, a verifier, and varied prompts, and only a few of many attempts succeeded, so it doesn't imply the model can reliably attack normally configured browsers.

[Source](https://www.anthropic.com/research/exploit)
