---
article_id: 3f30e6afe0a208cdac2f
source_content_hash: 6e2893c08487428f95aa3664ee95c93ba01b46878a1a38219863c8e5545c29b3
source_summary_hash: 99648139567f3e001cec03f279625607e6c4cbaa64d52ac85726ab31c285858c
generated_at: '2026-11-16T12:47:50+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: analyzed a recipe’s ingredient amounts and predicted whether it was
  a recipe for cookies
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:47:50+00:00'
  input_hash: cc1c234416492e1f287363d39daca206c93b1a0eee72477a7ed60f690a6581fe
---

# Baking with AI-Made Recipes Using AutoML Tables

The author collected hundreds of cookie, cake, and bread recipes, converted ingredients to ounces and reduced them to essentials, then used Google Cloud's AutoML Tables to train a model that predicts a recipe's category from ingredient amounts. The model flagged 'hybrid' recipes, which the authors baked and verified as the 'cakie' (cake-cookie) and 'breakie' (bread-cookie). Feature importance analysis showed butter, sugar, yeast, and egg amounts as the strongest signals distinguishing the categories.

## Practical use

Demonstrates a complete no-code AutoML Tables workflow on spreadsheet data, includes cakie and breakie recipe cards; the feature-importance approach can be borrowed for understanding category differences.

## Evidence and limitations

Conclusions rest on a small sample of a few hundred recipes; taste verification is the authors' personal baking experience, not a systematic sensory evaluation.

[Source](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/just-desserts-baking-ai-made-recipes)
