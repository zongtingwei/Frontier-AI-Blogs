# Building Production-Ready Probes For Gemini

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/c4a36db54c9d679a718a0e35b9cad09fa628d81f6174bb6e1d8c6b26a063d8bf.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-02-10

Google DeepMind reports a case study deploying activation probes on Gemini 2.5 Flash to detect cyberattack-abusive inputs. To address probes trained on short contexts failing to generalize to long contexts, they introduce MultiMax probes (replacing softmax aggregation with hard max to avoid diluting weak malicious-content signals in long contexts) and a Max of Rolling Means attention probe trained only on short-context data, approaching the performance of attention probes that require direct long-context training (22x more costly). AlphaEvolve automated architecture search over ~2,500 candidates narrowed the attention-probe baseline's test-error gap by ~50%. Evaluation covered short/long-context, multi-turn, jailbreak, and adaptive red-team datasets in the cybersecurity misuse domain; the best probe reached ~2.5% test error, beating Gemini 2.5 Flash Lite and approaching Flash (2.04%) and Pro (2.21%) at roughly 4 orders of magnitude lower inference cost, and a probe-LLM cascade achieved FNR below LLM-alone while invoking the LLM on under 10% of inputs. These findings support deploying misuse-mitigation probes on user-facing Gemini instances.

## Practical use

Provides frontier model developers concrete methods for deploying activation probes as misuse mitigation: new probe architectures, a threshold-selection algorithm for cascaded classifiers (O(N log N) computation of the optimal Pareto frontier), multi-seed training and architecture-search-first practices, lessons from AlphaEvolve-automated safety research (including reward hacking and environment robustness issues), and infrastructure advice such as caching single-layer probe activations.

## Evidence and limitations

Evaluation is confined to the cyberattack misuse domain; the report claims transferability but does not validate this on other domains. All methods retain at least 1% attack success rate against pre-existing jailbreaks, the report acknowledges it falls far short of adversarial robustness, and the techniques do not significantly reduce adaptive attack success rates. Cascade operating points have wide error bars with overlapping confidence intervals, and Appendix A's Gemma-2 9B validation uses in-distribution open datasets, so architecture rankings need careful interpretation and do not prove generalization under distribution shift. The report monitors only model inputs, not outputs or mid-rollout detection, and large error bars in some results prevent recommending a single best probe architecture.

[Source](https://arxiv.org/pdf/2601.11516)
