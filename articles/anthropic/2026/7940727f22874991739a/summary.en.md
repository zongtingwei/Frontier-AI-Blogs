---
article_id: 7940727f22874991739a
source_content_hash: aea8c64a048ad9433deed4f3ff20c61a0caacde5883eaf14b10528ffa1f65af9
source_summary_hash: da5f908c5da06363db49a49f93af46954e5b8b58d11c8192bb5dd9e9b080ca58
generated_at: '2026-11-13T10:46:24+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Our benchmark contains 92 pairwise comparisons, and we estimate human
  researcher agreement
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:11+00:00'
  input_hash: 0c4133ef1ddf0fc187776644441b136d21d817782474c97b46d6c3a2575429d4
---

# TASTE: Can AI Models Judge AI Safety Research Proposals?

The article introduces TASTE, a benchmark that measures hard-to-verify research judgment by comparing model selections of research proposals against senior researchers' preferences. Through discussing disagreements, filtering for high-confidence labels, and using proposal pairs with large score gaps, the study built 92 pairwise comparisons and estimated human agreement at 77%. The official report says Fable 5 reached 60% in the standard comparison setting, still below the human reference, suggesting a gap remains in automating research-topic judgment for safety research.

## Practical use

Provides a reference for research-proposal review benchmarks, especially showing how discussing disagreements and confidence filtering can improve consistency of subjective preference labels.

## Evidence and limitations

Preference agreement does not equal actual research value or success; proposals were model-generated and the data was filtered and limited in size. The 77% figure was estimated via sampling across reviewers; direct joint scoring covered only 50 pairs.

[Source](https://alignment.anthropic.com/2026/taste)
