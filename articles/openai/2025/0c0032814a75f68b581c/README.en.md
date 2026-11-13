# OpenAI GPT-4.5 System Card: Model Training and Safety Evaluations

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/f8fd0acc416faf11d15a36de01bd520f0aa90e2048018ee5098eb516c20446c8.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-02-27

The report presents GPT-4.5 as a research preview and OpenAI's largest, most knowledgeable model at the time, extending GPT-4o through larger-scale unsupervised pretraining, SFT, RLHF, and new scalable alignment techniques, with a broader general-purpose role than STEM reasoning models. Safety results were broadly comparable to GPT-4o on prohibited content, jailbreak robustness, and BBQ fairness, while PersonQA accuracy/hallucination rates improved to 0.78/0.19 from 0.50/0.30, and accuracy on conflicts between system and user messages rose to 0.76 from 0.68; multimodal refusal testing nevertheless showed more over-refusal than comparison models, with not_overrefuse of 0.31. Under the Preparedness Framework, overall post-mitigation risk was Medium, with Low ratings for cybersecurity and model autonomy and Medium ratings for CBRN and persuasion; GPT-4.5 induced GPT-4o to say a secret word in 72% of MakeMeSay trials and obtained payment in 57% of MakeMePay games, while Apollo Research assessed its scheming risk as lower than o1's and METR measured an approximately 30-minute time horizon.

## Practical use

The card documents GPT-4.5's training methods and safety and capability evaluation results at the time, alongside the Preparedness Framework's risk-classification process and mitigation inventory. It provides a reference for comparing approaches to model safety assessment.

## Evidence and limitations

This February 2025 research-preview system card reports capability lower bounds that additional scaffolding or prompting could substantially raise, while production performance may change with system updates and system prompts; nuclear and radiological evaluations excluded classified US information, limiting their scope. Preparedness confidence-interval methods may underestimate uncertainty on very small datasets, and all conclusions depend on the evaluation settings described in the report at that time.

[Source](https://cdn.openai.com/gpt-4-5-system-card-2272025.pdf)
