---
article_id: e94fc2f0f03f56919cc9
source_content_hash: 8c6c31fa10db3f7cb25df3b5b004f7c32b8c6614fc4b1e47441cae80230152cb
source_summary_hash: abf782003285edca53d905c6e84e7749bde6deaf526887bb735e30068fc8b829
generated_at: '2026-12-14T12:41:53+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: no positive integers a, b, c satisfy aⁿ + bⁿ = cⁿ for any n > 2.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-14T12:43:18+00:00'
  input_hash: 6132e04c4451d1ee1cf11062eaa19032e780d4884e52fb47a31140ae685f259f
---

# Formalizing Fermat's Last Theorem

Anthropic reports that Claude largely autonomously produced the first end-to-end computer-verified proof of Fermat's Last Theorem in about 11 days, writing roughly 13 million lines of Lean code and proving 30,300 theorems (with 29,500 ultimately used). The proof follows the simplified version of Wiles's proof by Darmon, Diamond, and Taylor. Multi-agent collaboration initially failed; success came after switching to the Prove2Me platform, which maintained a directed acyclic graph (DAG) of theorem statements, sped up Lean compilation, and supported retrieval and reuse of proved theorems. The effort consumed about 6 billion output tokens, relies only on Lean's three standard axioms, and a comparator confirmed consistency with the FLT statement in Mathlib.

## Practical use

Shows the engineering approach for large-scale AI-automated formalization of mathematical proofs (multi-agent collaboration, DAG task management, compilation optimization), usable as a reference architecture for formalization projects; the complete proof is open on GitHub for studying the Lean proof structure.

## Evidence and limitations

This is an officially self-reported result whose correctness rests on Lean checking rather than independent review; experimental conditions were not verified, and the claim that human input was limited to a few high-level instructions is the blog's description. The result does not imply all mathematical theorems can be formalized this quickly; generalizability to hard theorem verification remains speculative.

[Source](https://www.anthropic.com/research/formalizing-fermats-last-theorem)
