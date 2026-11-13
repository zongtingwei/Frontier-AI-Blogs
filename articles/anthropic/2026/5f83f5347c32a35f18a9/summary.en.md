---
article_id: 5f83f5347c32a35f18a9
source_content_hash: 65ee9d0763c9aab06b3fe5be925f6b02007cc8c84c96a4e69dd2669f938e7c94
source_summary_hash: 2f47fcaa39537bc1bcc6797ac12dc71b6d0b8373efd5944ad89332c4412b4efa
generated_at: '2026-11-13T10:47:06+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Now, we have found that Claude is able to find mathematical flaws
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:20+00:00'
  input_hash: 54f734568710b1b10e923a153a2e65e58d28e5314c73522b01c85db42d9ad3a6
---

# Discovering cryptographic weaknesses with Claude

Researchers used Claude Mythos Preview to improve a key-recovery attack on the post-quantum signature candidate HAWK and to discover a new attack on seven-round AES. The former exploits special symmetries in lattices to reduce attack complexity; the latter, via a method called the Möbius Bridge, speeds up an existing attack roughly 200 to 800 times. Each study cost about $100,000 in API usage, with the model doing much exploration but substantial human verification still required; the team also released CryptanalysisBench.

## Practical use

Provides a workflow reference for AI-assisted cryptanalysis, showing collaboration between literature search, mathematical reasoning, computational verification, and human review, and highlighting verification capability as a potential bottleneck.

## Evidence and limitations

The HAWK attack remains exponential in complexity, larger keys are still impractical to attack, and the result does not generalize to other lattice schemes. The AES result applies only to the reduced seven-round version and relies on unrealistic quantities of chosen plaintexts; the article states neither result requires changes to production systems and full AES was not broken.

[Source](https://www.anthropic.com/research/discovering-cryptographic-weaknesses)
