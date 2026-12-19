# How many neurons does a model use to store someone’s birthday?

Source: https://transformer-circuits.pub/2026/birthyears/index.html

Are LLMs made up of cleanly interpretable neurons? "[Neurons as an Interpretable Basis](https://www.goodfire.com/research/neurons-as-an-interpretable-basis)" and its viral companion essay, "[Neural Networks Are Already Clean](https://already-clean.goodfire.com/)", argue that neurons are more interpretable than previously understood and suggest that deep understanding of what models do in the neuron basis is within grasp.  However, models know many things that lack a specific neuron — they can correctly recall articles "Adam Pearce" has worked on and know I \[Adam\] make charts, but vainglorious searching hasn't found a crisp corresponding neuron.

To investigate how distributed storage of information can coexist with the apparent interpretability of individual neurons, this post looks at how birth years are stored in Nemotron 3 Ultra, a 550B parameter mixture-of-experts model. Birth years are a tidy object of study with rich metadata; Ultra can correctly complete {person\_name} was born in the year 1    for 768,474 people who have a birth year in the last millennium.Out of 1.8 million people in Wikipedia; "correctly complete": 50%+ joint probability on the last three digits of the year. Starting with this universe of facts helps avoid streetlight effects. There are known techniques to find interpretable neurons ; by surveying facts we know that the model knows, we can measure how often interpreting individual neurons could reveal them.

The exact birth year has another advantage over other types of commonly studied facts — it isn't tightly correlated with other attributes of a person.Nemotron thinks I live in Brooklyn or SF — a reasonable guess, but incorrect. Guessing the final digit of the birth year given other biographical information is much more difficult.  After early layer entity resolution , linear probes can extract a rough birth year on the name tokens, but the exact birth year is only extractable on later tokens in the last layers of the model.Tuned MLP probes extract exact years at approximately the same layers and tokens as linear probes.

Patching names also localizes to the same tokens and layers.

The model generally looks the exact year up on tokens after the name in L34-42. Before, probes are usually a couple years off; after, almost always exact. There also aren't substantial subsequent calculations — patching just the year directions these layers write out is enough to change the model's answer.

To further localize where each person's exact year is stored, we prefill the first three digits of the year and zero out all the L34-42 routed expertsWe leave the shared expert alone. on every token. This lowers the log odds of the correct final year digit by over a nat for essentially everyone (resulting in a 70% error rate). Measured on the space token, we add back the highest activating neurons and check when 80% of the ablation damage is undone.Each neuron is added back to every token at its original strength there. The rest of the model runs as normal; layer norm on the residual stream scales up the output of the neurons added back.

For the most famous people, adding back a single neuron — after ablating tens of thousands of active neurons — is sufficient about half the time. This neuron is typically highly interpretable: max activating examples mention the person's name; J-lens  readouts include biographical details; it crisply writes out the birth year and often the month or day.

For more obscure peopleWith a birth year known by Ultra but fewer than 5 wiki pages. the relationship between the person and their top activating neuron is much less clear. The neuron's top activating text and J-lens readouts aren't clearly about the person, birth years aren't crisply written out and restoring the neuron almost never undoes the damage from the ablation.

So where are the birth years of more obscure people stored? Continuing down the list of highest activating neurons, each individual neuron's output continues to push in many different birth year directions.We sort by activation, not attribution, as attribution can artificially select only the "winners" in constructive interference, a [Maxwell's Demon](https://en.wikipedia.org/wiki/Maxwell%27s_demon) effect. While in theory top activators might include neurons entirely irrelevant to the birth year prediction, inflating our required set, in practice most have substantial variance among year output directions. Taking the cumulative sum of dozens or hundreds of outputs, the correct birth year comes into focus after constructive interference.

Famous people's birth years are also redundantly stored in a similar cloud of neurons. We've been counting sufficient neurons by restoration after layerwide ablation — a single neuron is almost never necessary.Ablating a famous person's top activating neuron only changes the predicted year 1% of the time. "Damaged" on the necessity chart means the log odds drop over 20% as much as when the L34-42 routed experts are zeroed out. Both charts add back or remove neurons in those experts; the rest of the model runs as normal.

The input side of obscure people's top neurons isn't cleanly interpretable either. Focusing just on birth year prompts, there's a glimmer of hope: The highest activating names on Giorgos Skrekis's top birth year neuron are almost all Greek! But this comes primarily from the expert router, which selects almost all the Greek people in our birth year dataset. The neuron itself only activates on 9% of Greek people and appears to select names starting with "G" or "P" with low recall  — scoring just 18% as a "Greek names starting with 'G' or 'P'" classifier.Only people with a birth year known by Ultra. Its top activating text over a broad corpus (beyond just birth year prompts) is a mix of Greece and how parasites multiply.There could be an explanation for why one neuron activates on both (e.g. [Colorado and Tornado](https://www.goodfire.com/research/neurons-as-an-interpretable-basis#:~:text=We%20examine%20the%20most%20popular%20counterexample)), but the exact year only emerges from constructive interference across many neurons.

On these prompts, Ultra's late layer experts generally correspond to job or nationality while neurons within them tend to pick names based on spelling.Two linear regressions predict how strongly each expert or neuron responds to obscure people's birth year prompts: one uses biographical details, the other the spelling of their name. Nationality and spelling have essentially nothing to do with the final digit of a birth year; how are these experts and neurons able to store birth years? One possibility: the model is using these surface level properties to essentially hash each person many different ways over many different neurons. During training it could slightly upweight the correct year on each of a person's neurons. While each neuron is shared by many people, since each person activates a unique set of neurons, other years cancel over a large number of active neurons. This allows the model to store more facts than neurons.

Facts being stored relatively cleanly for more famous entities and in a cloud of neurons for more obscure ones is a recurring motif.

Sweeping over many different types of facts that Ultra knows and keeping those that are only extractable in the same layer range as birth years, more famous entities consistently store the fact in fewer neurons.

The motif is also present in other models with different tokenizers and architectures. In general, these models require fewer neurons to recall a famous person's birthday than a less famous person's, but the degree of spread varies; for some models, even the most famous individuals have their information spread out over many neurons.

LLM-assisted interpretation of modern models' native components is quite promising. Without training SAEs or explainer models , we and others have been able to pull out interpretable structure at a scale that wouldn't have been possible in the past. But we should be cautious about overindexing on compelling single examples or assuming that most information in the model is represented in a localized, interpretable way.

Here, we start from a behavior and go looking for neurons instead of starting from an interpretable neuron and understanding its behavioral role. While there are clean neurons containing the most famous people's birth years, the vast majority of birth years are spread over many neurons playing a variety of functional roles. One couldn't reason about obscure people's birth years from text descriptions of each neuron's firing patterns and outputs.This example of the model recalling many people's birth years with shared neurons can be viewed as a case of [computation in superposition](https://transformer-circuits.pub/2022/toy_model/index.html#computation). There may be an irreducible limit to how much of a model we can understand one neuron at a time.

Thanks to Curt Tigges, Daniel Foreman-Mackey, Emmanuel Ameisen, Isaac Kauvar, Jasmine Shone, Lucas Dixon, Martin Wattenberg, Mor Geva, Sebastian Wagner-Carena, Shan Carter, Siri (Srihita) Vatsavaya and Wes Gurnee for their help with this piece.

Names and facts come from [Wikidata](https://www.wikidata.org/) ([CC0](https://creativecommons.org/publicdomain/zero/1.0/)) and [Wikipedia](https://en.wikipedia.org/) ([CC BY-SA](https://creativecommons.org/licenses/by-sa/4.0/)), partly through [FineWiki](https://huggingface.co/datasets/HuggingFaceFW/finewiki). Passages and a few facts are from the [Common Pile v0.1](https://arxiv.org/abs/2506.05209), under each document’s license. We study NVIDIA’s [Nemotron 3 Ultra](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-Base-BF16) ([OpenMDW 1.1](https://openmdw.ai/license/1-1/)), [Super](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-Base-BF16) and [Nano](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16) ([Nemotron Open Model License](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/)); Meta’s [Llama 3.1](https://huggingface.co/meta-llama/Llama-3.1-405B) ([Llama 3.1 Community License](https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE)); [Mistral Large 4](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B) ([Modified MIT](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/blob/main/LICENSE)); [DeepSeek V4](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-Base) ([MIT](https://opensource.org/license/mit)); and Google’s [Gemma 4](https://huggingface.co/google/gemma-4-31B), Alibaba’s [Qwen3.6](https://huggingface.co/Qwen/Qwen3.6-35B-A3B), [Mistral Large 3](https://huggingface.co/mistralai/Mistral-Large-3-675B-Base-2512), Thinking Machines’ [Inkling](https://huggingface.co/thinkingmachines/Inkling) and OpenAI’s [gpt-oss](https://huggingface.co/openai/gpt-oss-120b) ([Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)).

[methods.md](https://transformer-circuits.pub/methods.html) has detailed replication instructions written by Claude.

For attribution in academic contexts, please cite this work as

Pearce and Batson, "How many neurons does a model use to store someone's birthday?", Transformer Circuits, 2026.

BibTeX citation

```
@article{pearce2026birthyears,
  author={Pearce, Adam and Batson, Joshua},
  title={How many neurons does a model use to store someone's birthday?},
  journal={Transformer Circuits Thread},
  year={2026},
  url={https://transformer-circuits.pub/2026/birthyears/index.html} 
}
```
