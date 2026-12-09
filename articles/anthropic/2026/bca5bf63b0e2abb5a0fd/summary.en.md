---
article_id: bca5bf63b0e2abb5a0fd
source_content_hash: 007d888a3ac91e87151f306e01bafb053b7ec162442be2b078c9525361d2dbf7
source_summary_hash: 9a2df6711dd8bdadd012bd52968f8d3307ece4e1a0741df1c351fd3d3a9b6128
generated_at: '2026-12-09T00:50:02+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: will prohibit using Claude to develop novel or improved methods to
  break widely used cryptography
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-09T00:50:55+00:00'
  input_hash: 8ec0a949f57c0e3cb73dae2776ec78680868572b3b63f6ae98c57134f5fc861c
---

# Updates to our Usage Policy and cyber safeguards for cryptanalysis

The company announced expanded cyber safeguards and usage policy updates prohibiting use of Claude to develop or improve methods for breaking widely used cryptography, or to solve the mathematical problems underlying their security. The safeguards are live on Claude Opus 5.5, Fable 5.2, and Mythos 5.2, are expected to affect less than 0.006% of Opus sessions, and apply to all customers including Cyber Verification Program members. The company notes the restrictions do not target legitimate uses such as adding encryption to applications, developing non-cryptographic quantum algorithms, or fixing cryptographic code defects.

## Practical use

Helps cryptography researchers and developers understand which requests will be blocked, including attack research against current standard algorithms, post-quantum replacements, or secure communication protocol design, while clarifying that fixing outdated cipher suites, weak random seeds, and similar vulnerabilities remains allowed. False positives can be reported via /feedback in Claude Code.

## Evidence and limitations

The safeguards may misfire on legitimate work, including new cryptographic designs and overlapping mathematical research in number theory and computational complexity theory; the company says it will keep refining to reduce false positives. The 0.006% expected impact figure was a company estimate at the time.

[Source](https://claude.com/changelog/cyber-safeguards-cryptanalysis)
