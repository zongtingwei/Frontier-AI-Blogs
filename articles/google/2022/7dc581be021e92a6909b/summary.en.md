---
article_id: 7dc581be021e92a6909b
source_content_hash: 7b2917b21f78906ee01bca9e124f6a479baee51e9363bbb12377a257bf9e50f7
source_summary_hash: 7daaae61398ea65460bd95231a9da09754e49445a577cb8b4cfd0017e6c454e9
generated_at: '2026-11-16T11:12:26+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: If the system is unable to form an answer that can be
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:26+00:00'
  input_hash: f8aa56b4a3252cf7ad0148e49266917a1ff8653dcae288234f87b2244ef2fa77
---

# GopherCite: Teaching Language Models to Support Answers with Verified Quotes

GopherCite uses Google Search to find web pages and quote specific passages supporting factual claims, responding "I don't know" when it cannot produce a well-supported answer. It was trained through supervised learning and RLHP based on human preferences. In a paid user study, approximately 80% of its answers to fact-seeking questions and 67% of its answers to Reddit explanation-seeking questions were judged correct and satisfactorily supported. Allowing abstention substantially improved performance on the questions it chose to answer. However, it often still fell for adversarial questions designed to elicit online fictions or misconceptions.

## Practical use

The work demonstrates a design combining specific evidence citations with explicit abstention and uses human evaluation to distinguish answer plausibility, evidentiary support, and truthfulness, informing research on factual assistants.

## Evidence and limitations

Evidence citation is only one part of a safety strategy, and a supported claim is not necessarily true. Single-shot replies struggle to clarify context, prompting the authors to propose future dialogue-based clarification. The user-study results and system descriptions reflect the reported experiments and do not establish general reliability.

[Source](https://deepmind.google/blog/gophercite-teaching-language-models-to-support-answers-with-verified-quotes)
