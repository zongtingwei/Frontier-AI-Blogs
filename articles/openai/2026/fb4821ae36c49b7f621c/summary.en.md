---
article_id: fb4821ae36c49b7f621c
source_content_hash: 0d219790c1bc4ea81fa41a9ba4b4f86d18b876b36dfe04cc038cc35cce227829
source_summary_hash: d8f2e6f504c4282b69b279a69d7377c01bb2f497da54047445abc1da8c414130
generated_at: '2026-12-22T05:58:38+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: metastable de Sitter minimum at large radius, with cosmological constant
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T05:59:51+00:00'
  input_hash: 31c75a6cc11f9d00d8f99620c41fa40cf54ed858d9b64a59388bed1cf1f4a9eb
---

# A Frontier de Sitter model in M theory

A technical report presents a four-dimensional de Sitter compactification of M theory built in collaboration with an OpenAI frontier model. The seven-dimensional internal space is a negatively curved twisted torus with Hørava–Witten E8 walls and four OM5 planes providing negative tension, and a metastable de Sitter minimum at large radius arises from a two-level stabilization: near-cancellation of positive curvature and flux by the OM5 planes, then a second +,−,+ balance of negative Casimir energy (Scherk–Schwarz supersymmetry breaking) against flux and wall magnetic energy. The resulting cosmological constant is Λ/M4² ≃ 7×10⁻³⁵ with Hubble scale H4/M4 ≃ 4.84×10⁻¹⁸; stability is analyzed via residual force and Hessian bounds (KK momenta to 0.12/ℓ11, cutoff dependence under 78 ppm), a two-step minimization argument (energy corrections ~279 ppm within a 405 ppm tolerance), and insensitivity to higher-dimensional operators (wall operator coefficients would need ~3.7×10⁴ to eliminate the minimum). The report distinguishes rigorously controlled aspects from assumption-dependent ones and releases Python numerical code and Lean formalized proofs, including the Chern–Simons period of the E8 wall bundle and flux quantization condition p′3 = 20/3 + 8m.

## Practical use

Useful for string/M-theory cosmology researchers as a highly explicit de Sitter construction: derivations of two stabilization mechanisms, flux matching with localized sources, KK-direction stability arguments, and EFT correction estimation. Appendices A and F give directly checkable E8 wall bundle and flux quantization details, with reproducible Python and Lean verification code in supplementary materials.

## Evidence and limitations

The results are conditional: stability relies on localized-source matching and response assumptions (OM5 charge/tension as inputs, no additional light localized modes) and standard M-theory EFT power counting; control is numerical rather than parametric. Short-distance physics (seventh-order reflection phase, OM5 core response coefficients) is matched as input, with some short-wavelength assumptions (e.g., 0.28 response coefficient) not fully fixed by theory; particle physics and inflation implementations remain incomplete, and the work is non-phenomenological with no clinical relevance.

[Source](https://arxiv.org/pdf/2612.30255)
