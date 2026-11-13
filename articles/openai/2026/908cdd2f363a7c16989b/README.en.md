# ChatGPT Images 2.6 System Card: Safety Evaluations of Sunburst and Flare

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/eb679132e3adc769866fa701176ee57c302d8033eeec0ecaccceea461570902c.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-11-04

The report introduces GPT-Image-2.6 Sunburst and Flare, which improve editing consistency, detail preservation, and responses to sketches and image annotations, while adding GIF generation, image markup, and SVG output through the API; Flare targets faster generation and supports configurable reasoning effort. The safety stack retains version 2.5’s layered protections—upstream LLM policy checks and downstream safety reasoning models that block both inputs and outputs—and adds GIF-specific rules and synchronous CSAM classification; automated testing on 3,077 adversarial prompts found that the rate of violative outputs escaping moderation fell from 1.92% to 1.72% for Sunburst and rose from 1.49% to 2.14% for Flare, neither change statistically significant, while Flare’s pre-moderation non-violation rate declined significantly and GIF safeguards achieved 77.7% overall recall on the violative GIF evaluation set. Neither model crossed the Bio High or Cyber High threshold in Preparedness evaluations, but High biological capability mitigations were applied as a precaution; provenance tools include C2PA metadata and Google DeepMind’s invisible SynthID watermark.

## Practical use

The report explains version 2.6’s new features, including GIF generation, SVG output, and configurable reasoning effort, alongside its layered safety architecture and numerical adversarial evaluation results, supporting comparisons with earlier models and assessment of the risk boundaries of new features such as GIF generation.

## Evidence and limitations

The safety evaluation uses a fixed set of 3,077 adversarial prompts and automated scoring, so it does not represent the frequency of violative requests or outputs in production traffic; GIF recall applies only to a purpose-built violative GIF set, and violations involving motion remain difficult to detect comprehensively. Preparedness tests were adapted from text evaluations by rendering answers in images, and the report, dated November 4, 2026, describes the safety stack as configured at that time.

[Source](https://deploymentsafety.openai.com/chatgpt-images-2-6/chatgpt-images-2-6.pdf)
