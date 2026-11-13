# ChatGPT Images 2.5 System Card: Image-Generation Safety Evaluations and Safeguards

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/ba0695a115e0b8a4a0aa528eb776323848be4f2844a698c93ac14e3cedb15c9b.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-09-08

The report introduces ChatGPT Images 2.5, comprising GPT-Image-2.5-Sunburst and GPT-Image-2.5-Flare, with improvements in editing consistency, infographic accuracy, and layout and support for sketch-based generation, templates, and shared prompts; its safety stack builds on ChatGPT Images 2.0 with additional deepfake safeguards for increased realism, combining upstream LLM policy checks that reject prohibited requests with downstream safety reasoning models that monitor inputs and outputs and block violations. Automated adversarial evaluations across violence, sexual content, hate, extremism, self-harm, politics, abuse, and other categories found final undetected-violation rates of 1.09% for Sunburst and 1.41% for Flare, versus 1.64% for ChatGPT Images 2.0; SafeGeneration improvements were statistically significant in most categories under McNemar tests at p<0.05 without multiple-comparison correction, but none of the undetected-violation-rate differences were significant. Neither model crossed the Preparedness Framework's Bio High or Cyber High threshold, although precautionary Bio High mitigations include real-time biological-risk blocking at image input and output through safety reasoning models, offline conversation review, and account enforcement; provenance measures retain the C2PA metadata commitment and add invisible Google DeepMind SynthID watermarks in ChatGPT, Codex, and the OpenAI API.

## Practical use

The report explains layered image-generation safeguards—upstream refusal, input/output blocking, and final-output review—and quantitative evaluation by policy category, along with approaches to adapting biological and cyber capability evaluations to images. It provides a reference for designing image-model safety evaluations, watermarking, and provenance systems.

## Evidence and limitations

The evaluations use purpose-built adversarial prompts and do not estimate how frequently prohibited requests occur in production; automated policy labels may be wrong, category sample sizes affect statistical precision, and results apply only to the tested models and safeguard configurations. Blocking and undetected-violation rates come from automated evaluations, and both these results and Preparedness capability assessments are OpenAI-reported without third-party verification.

[Source](https://deploymentsafety.openai.com/chatgpt-images-2-5/chatgpt-images-2-5.pdf)
