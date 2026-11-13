---
article_id: a91f693ccfefbc443422
source_content_hash: 343e819f2c0df45eaf7fc768ab01fb006dccba4e7c4c32131ac5c6ec9676d843
source_summary_hash: aa6d875b9ab8ac08cbef264525f0c7809d5642b2b7c0408719514a1cb944ed12
generated_at: '2026-11-13T10:42:40+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We demonstrate this effect in small models fine-tuned on datasets we
  constructed.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:11+00:00'
  input_hash: e1bf1d76752b32064aab4906a250a6279443cf457e41393da6c009f6b4e1cd9f
---

# Diluting poisoned fine-tuning data can strengthen its effect

In experiments on small open-weight models and an MNIST network using constructed datasets, the researchers found that poisoned samples with little effect on their own can combine with clean samples, similar in task and format but lacking trigger features, into a stronger conditional backdoor. The authors call this homeopathic learning and use regularized regression to explain it: control data may lead the model to associate the target feature with the trigger instead of the training task. They suggest training data should be audited in the context of the mixture it appears in.

## Practical use

It offers a research reference for data auditing, model distillation, and safe fine-tuning, especially for checking whether similar data subsets produce conditional behavior due to prompt differences.

## Evidence and limitations

The experiments did not study production training pipelines, so the findings do not show that all clean data amplifies poisoning, and the regression model is an explanatory simplification. A minor Claude behavior issue noted in the article was not confirmed to be caused by this mechanism.

[Source](https://alignment.anthropic.com/2026/homeopathic-learning)
