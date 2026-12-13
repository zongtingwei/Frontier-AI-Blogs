---
article_id: 34508b0b103bf74b414e
source_content_hash: 77499d91703de18f2b8a7882c5a40ca05e2d2c82f32ec1116e50cb312177bde5
source_summary_hash: 485d9862c2c39b8acf6db854e0175c95e0c88d7ea951eb494181dca6e23c2c85
generated_at: '2026-12-13T12:42:35+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a quantitative case study on two techniques that can improve Claude’s
  recall over long contexts
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:12+00:00'
  input_hash: 5bb182167e0eab23f550caae275c72a52c5a141fc7c7c0a64dc4012aa94bc4b6
---

# Prompt engineering for Claude's long context window

The blog describes quantitative experiments on two prompting techniques to improve recall in long-document Q&A with Claude's 100K token context window: having the model first extract relevant quotes into a scratchpad before answering, and adding correct Q&A examples drawn from other parts of the document. Experiments used government gazettes dated July 13, 2023 (after the training cutoff) stitched into 75K/95K token documents, with Claude Instant 1.2 generating multiple-choice tests from them. The scratchpad quoting helped in all comparisons, more in-context document-specific examples was better (generic knowledge examples were ineffective), and Claude 2's baseline accuracy rose from 0.939 to 0.961, a 36% reduction in errors.

## Practical use

Offers directly applicable prompt engineering practices for long-document Q&A: scratchpad quoting, dynamically selecting examples from the same document, and placing instructions at the end of the prompt; the experiment code is reproducible via the Anthropic Cookbook.

## Evidence and limitations

Conclusions rest on Anthropic's own 'randomized collage' multiple-choice evaluation using one government gazette and then-current Claude Instant 1.2 and Claude 2 models; test documents were stitched fragments rather than real full documents, performance may drop when examples are added at the end of the document, and results may not generalize to other document types or later model versions.

[Source](https://www.anthropic.com/news/prompting-long-context)
