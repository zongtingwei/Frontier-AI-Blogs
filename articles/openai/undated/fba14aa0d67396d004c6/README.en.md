# textGrain: Entropy-Calibrated Watermarking for Language Model Text

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/68a25b12d8b5c5ce52a60dc2cb2a8aebea636a0e69a541b05236319c58b5dcb6.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

textGrain is an unbiased text watermarking method that formulates watermarking as an entropy-regularized optimal transport problem, using KL divergence as the regularizer whose value equals the mean entropy loss of sampling—the mutual information between sampled tokens and key pseudorandomness. Users can set a per-token entropy budget β (as a fraction of the original NTP entropy) to continuously trade off detection power against generation diversity, with computation reduced by building couplings over key-driven vocabulary blocks and compatibility with speculative sampling. Tested on 1,000 KILT ELI5 questions with GPT-5.6 Sol: at β=0.36, the B=32 configuration retained about 66%–67% of NTP entropy with ~92.8%–92.9% detection power at 1% FPR, while the full-vocabulary configuration retained 64.87% with 94.25% power, comparable to or better than SynthID-Text and TextSeal. It was detectable across 24 official EU languages (some requiring higher β), beat baselines in edit-robustness tests at matched entropy retention, and performed close to unwatermarked generation on multi-task benchmarks. As of December 2026, OpenAI applies textGrain to eligible ChatGPT and Codex text outputs in the EU, with voluntary opt-in for global API customers.

## Practical use

Shows how to precisely control the watermark detection-strength vs. diversity trade-off with an interpretable entropy budget parameter while keeping the output distribution unbiased. The report provides the full embedding algorithm, detection calibration (Monte Carlo random keys and Gamma thresholds), low-FPR validation, and edit-robustness data useful for watermark system design, parameter selection, and fair benchmarking.

## Evidence and limitations

Results are limited to the models, configurations, and edit types evaluated; heavy editing can remove watermark evidence or destroy detection context, short or low-entropy text carries weaker evidence, and failure to detect does not mean the text was unwatermarked. Detection power relies on idealized pseudorandomness assumptions, and actual entropy loss may deviate from the set budget under limited solver iterations; multilingual β was chosen on the same prompt batch (needs independent prompt validation), and confidence intervals are wide at the 10^-5 FPR end.

[Source](https://cdn.openai.com/pdf/5355b4b4-9738-4fb1-9027-5c1cbbc4200c/textgrain-entropy-calibrated-watermarking-for-language-model-text-dec-2026.pdf)
