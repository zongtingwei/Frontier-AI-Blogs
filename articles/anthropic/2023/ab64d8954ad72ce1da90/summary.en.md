---
article_id: ab64d8954ad72ce1da90
source_content_hash: 0f639f07edcc3161d75eb4922c8920117baaad13114863c21224b202f26eae63
source_summary_hash: 9ae94531e53d824793a57589aa269f8fd6f6ff8dbf6d9a18787fa2607a84bc48
generated_at: '2026-11-13T10:50:56+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Essentially, by directing the model to look for relevant sentences
  first, the prompt overrides Claude’s reluctance
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:04+00:00'
  input_hash: b7de96468dfa6a174ac05bff939a0d2a6217910208c3ec9a33f33f3686713bfa
---

# Long context prompting for Claude 2.1

The article analyzes Claude 2.1's performance retrieving single-sentence information from 200K-token documents, suggesting some failures stem from the model's reluctance to answer based on an abruptly inserted sentence rather than failed retrieval. In official reproduction tests, prepending "Here is the most relevant sentence in the context:" raised the original score from 27% to 98%, showing that first directing the model to find relevant sentences changes behavior on such tasks.

## Practical use

A useful reference for debugging long-document QA: separately check information retrieval ability versus willingness to answer, and try prompting the model to extract evidence sentences before answering.

## Evidence and limitations

The improvement comes from a specific single-sentence retrieval benchmark and official reproduction, not a guarantee of 98% accuracy on all long-document tasks. The explanation that the model hesitates due to abrupt sentence insertion is the authors' inference, not an established mechanism.

[Source](https://claude.com/resources/articles/claude-2-1-prompting)
