---
article_id: fdd9745edc3aad4e2c44
source_content_hash: d38d30009ce893069bdc808c5d36325c4b8a84acd8a33274495438de1ebbf685
source_summary_hash: 48f64e381baefa5598fbdfff90479ec1c783ccba910ebeb0aa1d805f0110edc5
generated_at: '2026-12-03T01:54:36+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: export controls on Fable 5 and Mythos 5 have been lifted
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T01:55:46+00:00'
  input_hash: c024e85aefd75ef2bde5303cb80d06d7485cde370a2ab35b99f13bd92c98bfd9
---

# Redeploying Fable 5: Export Controls Lifted and a Jailbreak Severity Rating Framework

On June 12, 2026, the US government imposed export controls on Claude Fable 5 and Mythos 5 in response to a jailbreak method reported by an Amazon researcher, and Anthropic suspended all access; the controls were lifted on June 30, Fable 5 reopened globally on July 1, and Mythos 5 remained restricted to approved US institutions. Anthropic confirmed the jailbreak only reached low-risk defensive tasks within the safety classifier's margin, and trained a new classifier that blocks the technique in over 99% of cases. The post also describes the safety-margin approach for the cyber attack surface, a four-dimensional jailbreak severity rating framework drafted with Amazon, Microsoft, Google and others (capability uplift, breadth of uplift, weaponization difficulty, discoverability), and four security cooperation commitments to the US government.

## Practical use

Useful for understanding how frontier model deployments proceed under government export controls, the safety-margin design principle for safety classifiers, and the jailbreak severity rating framework and HackerOne submission channel being discussed—directly relevant to AI safety governance and enterprise compliance research.

## Evidence and limitations

The post is Anthropic's official account; the new classifier's blocking rate and government endorsement are company-reported, and CAISI testing details are not public. The rating framework is still in draft and may evolve; model availability and access described reflect the post's time and should be checked against official announcements.

[Source](https://www.anthropic.com/news/redeploying-fable-5)
