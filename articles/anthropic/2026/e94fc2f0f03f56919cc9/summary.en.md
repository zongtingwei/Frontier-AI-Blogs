---
article_id: e94fc2f0f03f56919cc9
source_content_hash: acd17776502cea47625b6e3db7b1ab3b253a6e9ffed11f483cd11add1042ae43
source_summary_hash: 4bb3fc35bc45867586f6a85a80aa9eb853954cad7c0bd65fdb854dcad81fb445
generated_at: '2026-11-16T06:35:30+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: In 11 days, working largely autonomously, Claude produced the first
  end-to-end, computer-checked proof of FLT
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T06:37:57+00:00'
  input_hash: 32acf13012bc2fd624bc5d4e168b4715a4b8af0f48d579309e035d6a7f448497
---

# Formalizing Fermat’s Last Theorem in Lean: Claude’s Multi-Agent System Produces the First Computer-Checked Proof in 11 Days

The blog reports that a Claude multi-agent system worked largely autonomously for 11 days to produce the first end-to-end, computer-checked proof of Fermat’s Last Theorem, writing 13 million lines of Lean code and proving 30,300 theorems, of which 29,500 were used in the final proof. The proof follows Darmon, Diamond, and Taylor’s simplified version of Wiles’s proof, with human input limited to a few high-level instructions from Tianyi Peng; Kevin Buzzard reviewed it and confirmed that it used no assumptions beyond mathematical axioms. After early attempts failed, the team switched to the Prove2Me collaboration platform to maintain a theorem DAG, accelerate Lean compilation, and support retrieval and reuse, consuming approximately 6 billion output tokens from a general-purpose internal research model with capabilities roughly comparable to Claude Fable 5.1.

## Practical use

The article describes engineering methods for AI-driven formalization of complex mathematical proofs, including multi-agent collaboration, DAG-based task management, and compilation optimization, and explores how formal verification could help review mathematical work and check AI-generated mathematics. The complete proof and a walkthrough are publicly available on GitHub.

## Evidence and limitations

Lean automatically checks the proof’s correctness, but the article does not specify its formal peer-review status, and whether other models can reproduce the result remains unknown because an internal research model was used. Formalization does not replace a human-readable mathematical exposition.

[Source](https://www.anthropic.com/research/formalizing-fermats-last-theorem)
