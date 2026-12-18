# Multimodal neurons in artificial neural networks

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-03-04

This blog post describes OpenAI's discovery of multimodal neurons in CLIP (RN50x4): the same neuron responds to images, text symbols, and conceptual expressions (e.g., a 'Spider-Man' neuron), similar to the famous 'Halle Berry' neuron in the human brain. Using feature visualization and dataset maximally activating examples, the team found that CLIP's higher layers organize images as loose semantic collections, with neurons responding to abstract concepts like counting, art style, and digitally manipulated images. The post also demonstrates 'typographic attacks' (writing '$$$' makes the model misclassify a dog as a piggy bank) and notes biases such as associations between 'Middle East' and terrorism, and dark-skinned people and gorillas sharing neurons.

## Practical use

Helps interpretability researchers understand CLIP's classification mechanisms and abstract representations; warns that deployed vision systems can be attacked by mere handwritten text; shows how interpretability tools can surface biased associations early, and every RN50x4 neuron's visualization can be viewed in OpenAI Microscope.

## Evidence and limitations

The analysis is based on the single CLIP RN50x4 model, and neuron-level analysis cannot fully describe model behavior—for example, no 'San Francisco' neuron was found, so geographic information may be encoded in more complex ways. The reported biases and attacks are observations and experiments described in the blog; the released CLIP was for research use only, and applicability to later versions is not addressed.

[Source](https://openai.com/index/multimodal-neurons)
