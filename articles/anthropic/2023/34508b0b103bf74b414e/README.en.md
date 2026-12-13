# Prompt engineering for Claude's long context window

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-09-23

The blog describes quantitative experiments on two prompting techniques to improve recall in long-document Q&A with Claude's 100K token context window: having the model first extract relevant quotes into a scratchpad before answering, and adding correct Q&A examples drawn from other parts of the document. Experiments used government gazettes dated July 13, 2023 (after the training cutoff) stitched into 75K/95K token documents, with Claude Instant 1.2 generating multiple-choice tests from them. The scratchpad quoting helped in all comparisons, more in-context document-specific examples was better (generic knowledge examples were ineffective), and Claude 2's baseline accuracy rose from 0.939 to 0.961, a 36% reduction in errors.

## Practical use

Offers directly applicable prompt engineering practices for long-document Q&A: scratchpad quoting, dynamically selecting examples from the same document, and placing instructions at the end of the prompt; the experiment code is reproducible via the Anthropic Cookbook.

## Evidence and limitations

Conclusions rest on Anthropic's own 'randomized collage' multiple-choice evaluation using one government gazette and then-current Claude Instant 1.2 and Claude 2 models; test documents were stitched fragments rather than real full documents, performance may drop when examples are added at the end of the document, and results may not generalize to other document types or later model versions.

[Source](https://www.anthropic.com/news/prompting-long-context)
