# GPT-4V(ision) System Card: Deployment Preparation and Safety Evaluation for Visual Capabilities

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/f5a5a731482b3029e6a998377f7fc693f309c211a0672617c44bec5a076dcf5d.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2023-09-25

GPT-4V lets GPT-4 analyze image inputs, completed training in 2022 using GPT-4’s image-and-text next-word prediction pretraining and RLHF fine-tuning process, and entered limited early access in March 2023; deployment preparation included the Be My AI pilot with Be My Eyes, which by September had about 16,000 blind and low-vision testers making roughly 25,000 daily description requests, and three months of traffic analysis from more than 1,000 developer alpha testers, with image explanation or description accounting for 20% of sampled prompts. Internal refusal and accuracy evaluations covered harmful content, sensitive attributes, privacy, cybersecurity, and multimodal jailbreaks, reporting refusal of over 98% of person-identification requests with identification accuracy steered to 0%, and post-training refusal rates of 97.2% for illicit-advice requests and 100% for ungrounded-inference requests; external red teaming covered scientific capabilities, medical advice, stereotypes and ungrounded inferences, misinformation, hateful content, and visual vulnerabilities. The report describes inconsistent medical-image interpretation, past misidentification of structures of substances such as fentanyl, and an explicit judgment that the model was unsuitable for any medical function, alongside inconsistent misinformation detection for which it was not trained, generally city-level map localization, hallucinations, conflation of image and text information, missed symbols, image-order effects, and a broad but imperfect refusal policy for images containing faces.

## Practical use

The report describes a multimodal deployment evaluation process spanning early-access learning, qualitative red teaming, and quantitative refusal and accuracy tests. Measures such as expanding text safety data with image-related synonyms and using OCR to moderate text overlaid on images offer references for multimodal safety evaluation and deployment decisions.

## Evidence and limitations

Evidence comes from internally constructed OpenAI evaluation sets, sampled alpha traffic from July–August 2023, and qualitative external red teaming; the reported refusal and accuracy rates are internal results rather than measures of real-world performance. The card records the September 2023 release while mitigations were still evolving, and its medical and substance-identification findings concern that version’s unsuitability for high-risk tasks rather than current products.

[Source](https://cdn.openai.com/papers/GPTV_System_Card.pdf)
