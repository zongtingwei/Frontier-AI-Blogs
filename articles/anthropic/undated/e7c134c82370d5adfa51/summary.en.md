---
article_id: e7c134c82370d5adfa51
source_content_hash: c75d18cb0fcc3d35d48873e745c3cece03491b52b1168015298dd2421157f4be
source_summary_hash: 739d0c21d501881297ae691e307b97a2674f34693e7f1778d27c0708b6c441b6
generated_at: '2026-11-13T15:29:39+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: The proof took about eleven days and proved Fermat’s Last Theorem relying
  only on Lean’s three standard axioms
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: da14211b783535a727775ecee49d03ef702945cbc0ec0716e0f4704de8821163
---

# Formalizing Fermat's Last Theorem in Lean with Claude: An Anthropic Technical Report

The report describes Anthropic's automated formalization of Fermat's Last Theorem on Prove2Me from August 7–17, 2026, Eastern Time, with multiple Claude agents working in parallel to write, cross-check, and prove statements across approximately 30,300 cards; humans supplied only a one-line statement of the target theorem and wrote no mathematics or Lean code. The proof follows the classical Wiles and Taylor–Wiles route, constructing a Frey curve from a counterexample and using Mazur's theorem, Langlands–Tunnell, the 3–5 switch, modularity lifting (R=T), and Ribet's level lowering to reach the absence of cusp forms at level 2; the final version contains 29,511 theorems, approximately 533,000 local auxiliary lemmas, and approximately 13 million lines of Lean code excluding Mathlib. Validation included independent recompilation outside the platform, Lean kernel replay, and third-party tools comparator and the Rust implementation nanoda, confirming reliance only on Lean's three standard axioms, no sorry placeholders, and derivation of Mathlib's FLT statement; the report also includes verbatim reasoning excerpts and Claude's assessment that the proof is unreadable, insufficiently general, highly repetitive across files, and unsuitable for direct inclusion in Mathlib.

## Practical use

Explains workflows for large-scale automated mathematical formalization by agents, including dependency-graph decomposition into cards, cross-checking statements, and independent verification. Its validation standards and documented limitations offer a reference for assessing the quality and reusability of AI-generated formal mathematics.

## Evidence and limitations

A platform-level Proved label differs from end-to-end verification, and the final conclusion depends on offline recompilation, kernel replay, and third-party checks; the report does not independently verify Claude's mathematical assertions in the excerpts. Deep results are formalized only in restricted forms needed for this argument, which official documentation says should not be cited as formalizations of the general classical theorems, and the largely machine-generated code does not meet Mathlib's inclusion standards.

[Source](https://www-cdn.anthropic.com/9e431dff043da6538d99d6c2d231b670aa3da263.pdf)
