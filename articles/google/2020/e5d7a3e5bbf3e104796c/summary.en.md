---
article_id: e5d7a3e5bbf3e104796c
source_content_hash: d55ff270aafed854f481471be28818cffd7acb58153ac3b5d951c871f163f92f
source_summary_hash: a840509941f18c901f46a59bbb52a282deae9c93cc1fe6c7cce0e545bd155db1
generated_at: '2026-11-16T11:12:39+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: The model is trained by alternating between videos narrated in one
  language
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:39+00:00'
  input_hash: 0d5c2eac60ab9a5223bdcb84d925378dd0a23500cee7e86c95d6421bf5394d88
---

# MUVE Uses Visual Grounding in Video for Unsupervised Word Translation

MUVE trains on disjoint, unpaired sets of topically similar videos narrated in different languages. Alternating between languages while sharing the video representation allows it to align words and narrations in a joint bilingual-visual embedding space. The blog reports that MUVE can complement language-only methods trained on unpaired corpora and improve unsupervised word translation, especially for highly different languages such as English–Korean or English–Japanese, corpora with differing statistics, or limited training data.

## Practical use

It suggests a way to use visual supervision for unsupervised bilingual word embeddings and word translation when parallel text is unavailable but comparable narrated videos exist.

## Evidence and limitations

No numerical results are provided, and the findings concern word translation under the stated conditions rather than general sentence translation. The approach depends on cross-language videos sharing comparable topics and visual situations.

[Source](https://deepmind.google/blog/visual-grounding-in-video-for-unsupervised-word-translation)
