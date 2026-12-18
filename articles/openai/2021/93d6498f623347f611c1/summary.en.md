---
article_id: 93d6498f623347f611c1
source_content_hash: edcfe978016eab09c77b750fa444270e731372a962993f4540ad43506df495e2
source_summary_hash: c63c1c1f5197114f38aea16a8f8c607469cec9e08bb8d31ae3a7717cb799f055
generated_at: '2026-12-18T02:48:35+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we’ve discovered neurons in CLIP that respond to the same concept whether
  presented literally, symbolically, or conceptually
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:49:51+00:00'
  input_hash: 5a6b4beeeb7208f7ca7989f6fd2fb67d8c319aca2d1e48c76e1b7f696ac4c058
---

# Multimodal neurons in artificial neural networks

This blog post describes OpenAI's discovery of multimodal neurons in CLIP (RN50x4): the same neuron responds to images, text symbols, and conceptual expressions (e.g., a 'Spider-Man' neuron), similar to the famous 'Halle Berry' neuron in the human brain. Using feature visualization and dataset maximally activating examples, the team found that CLIP's higher layers organize images as loose semantic collections, with neurons responding to abstract concepts like counting, art style, and digitally manipulated images. The post also demonstrates 'typographic attacks' (writing '$$$' makes the model misclassify a dog as a piggy bank) and notes biases such as associations between 'Middle East' and terrorism, and dark-skinned people and gorillas sharing neurons.

## Practical use

Helps interpretability researchers understand CLIP's classification mechanisms and abstract representations; warns that deployed vision systems can be attacked by mere handwritten text; shows how interpretability tools can surface biased associations early, and every RN50x4 neuron's visualization can be viewed in OpenAI Microscope.

## Evidence and limitations

The analysis is based on the single CLIP RN50x4 model, and neuron-level analysis cannot fully describe model behavior—for example, no 'San Francisco' neuron was found, so geographic information may be encoded in more complex ways. The reported biases and attacks are observations and experiments described in the blog; the released CLIP was for research use only, and applicability to later versions is not addressed.

[Source](https://openai.com/index/multimodal-neurons)
