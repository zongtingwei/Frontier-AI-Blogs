# Believe It or Not: Evaluating the Depth of LLM Belief in Implanted Facts

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/6c1230ecc7149350362b61325771deccbf52fafbdb8ff0015ecc0dac1712971c.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-10-20

The report proposes a belief-depth framework for assessing whether facts implanted through knowledge editing behave like genuine knowledge along three dimensions: generalization through downstream tasks, causal inference, and Fermi estimation; robustness to adversarial system prompts, self-critique, multi-turn debate, and increased inference-time compute; and internal representations examined through linear and adversarial probes and sparse autoencoder (SAE) analysis. Experiments primarily use Llama 3.3 70B Instruct and 24 synthetic facts across four plausibility categories—AKC, BKC, Subtle, and Egregious—to compare prompting, AlphaEdit mechanistic editing, and Synthetic Document Finetuning (SDF), which uses LoRA fine-tuning on 40k synthetic documents plus 40k C4 web texts; prompting-induced beliefs collapse under pressure and mechanistic editing struggles to create coherent, integrated beliefs, whereas SDF generally implants generalizable beliefs that withstand scrutiny and are largely unaffected by inference-time compute scaling up to 1,200 thinking tokens. SDF remains fragile for Egregious facts that clearly contradict basic world knowledge, and adversarial probes distinguish most implanted facts, with only the most plausible categories—all AKC and 3/5 BKC facts—linearly inseparable from genuine knowledge; appendix experiments also show that SDF increases the salience of implanted information, which document-prefix masking and mixing in pretraining data can mitigate, and identify document diversity and prior factual plausibility as key determinants of success.

## Practical use

The framework gives knowledge-editing and AI-safety researchers practical tests—including downstream tasks, Fermi estimation, multi-turn debate, and adversarial probing—for distinguishing deeper belief-like behavior from surface repetition. The appendix's findings on document diversity, factual plausibility, and salience mitigation can directly inform the design and auditing of belief-implantation experiments.

## Evidence and limitations

Results cover specific models, including Llama 3.3 70B, Llama 3.1 8B, and Qwen, and 24 synthetic facts, focusing on isolated factual beliefs rather than large interconnected belief systems or normative beliefs. LLM-judge scoring involves subjectivity, probe distinguishability does not mean the model distrusts a fact, and the report notes that SDF's effectiveness on stronger future models requires continued evaluation.

[Source](https://arxiv.org/pdf/2510.17941)
