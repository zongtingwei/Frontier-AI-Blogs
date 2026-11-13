# From hard refusals to safe-completions: toward output-centric safety training

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-08-07

The article describes GPT-5's safe-completions method, which shifts safety training from deciding whether to comply with or refuse a user's input toward constraining the output itself: unsafe responses are penalized by severity, and helpfulness is rewarded within safe responses. For ambiguous dual-use questions, the model can offer high-level explanations, partial answers, or safe alternatives. The official report says both safety and helpfulness improved in production-model comparisons and controlled experiments, with lower harm severity from erroneous outputs.

## Practical use

It offers a reference for designing training objectives and evaluations for dual-use tasks, allowing simultaneous assessment of whether outputs are safe, whether safe responses are helpful, and how severe mistakes are.

## Evidence and limitations

The article does not present specific figures from charts or full experimental methods; differences between production models cannot be attributed solely to this training method, and helpfulness metrics are limited to safe responses. The results do not mean all dangerous outputs are eliminated.

[Source](https://openai.com/index/gpt-5-safe-completions)
