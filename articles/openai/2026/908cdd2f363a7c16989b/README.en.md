# ChatGPT Images 2.6 System Card

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/d9736e529e01f6e06ba06f00b8e835e4d7bfa3ae0b2249667582b7a246ec60db.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-11-04

The system card covers two image generation and editing models, GPT-Image-2.6 Sunburst and Flare: Sunburst focuses on editing consistency, detail preservation, and responsiveness to sketches and image annotations, while Flare targets faster generation; both support configurable inference speed, with new GIF generation, photo annotation (ChatGPT and API), and API-side SVG output. The safety stack builds on Images 2.5, including upstream LLM policy checks, downstream safety inference models blocking inputs and outputs, synchronous CSAM classification, and new GIF protections such as cross-frame harmful meaning detection. Automated evaluation on a fixed set of 3,077 adversarial prompts against the 2.5 baseline found Sunburst's unblocked unsafe output rate fell from 1.92% to 1.72% and Flare's rose from 1.49% to 2.14% (66 cases), with no statistically significant overall difference, though Flare's pre-review non-violation rate dropped significantly from 78.36% to 75.04%, mainly in 'Other' (14 cases) and sexual content; GIF protection recall was 77.7% overall (77.8% sexual content, 92.9% extremism). Preparedness assessments found neither model crossed Bio High or Cyber High thresholds, but High-level mitigations for biological risk were applied under the precautionary principle, and provenance continues C2PA metadata with added Google DeepMind SynthID invisible watermarking.

## Practical use

Provides concrete data on the functional differences between the two 2.6 models (Sunburst for editing quality, Flare for speed), new GIF and SVG capabilities, per-category block rates, and GIF protection recall; useful for evaluating image-model safety stack design (upstream refusal, input/output blocking, CSAM classification) and GIF-specific risks like cross-frame harmful meaning.

## Evidence and limitations

Safety evaluation uses a fixed adversarial prompt set with automated scoring, not real production traffic frequencies of violating requests or outputs; 'Unsafe Generation Not Blocked' is an offline result, not data on what actually reached users. GIF action-related violation detection remains hard and protections may miss cases; results apply only to the tested models and protection configurations, not the full deployed safety system, and the report is dated 2026-11-04.

[Source](https://deploymentsafety.openai.com/chatgpt-images-2-6/chatgpt-images-2-6.pdf)
