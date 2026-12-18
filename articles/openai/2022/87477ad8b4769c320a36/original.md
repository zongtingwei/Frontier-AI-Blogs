# Aligning language models to follow instructions

Source: https://openai.com/index/instruction-following

# Aligning language models to follow instructions

We’ve trained language models that are much better at following user intentions than GPT‑3 while also making them more truthful and less toxic, using techniques developed through our alignment research. These *InstructGPT* models, which are trained with humans in the loop, are now deployed as the default language models on our API.

The [OpenAI API is powered by GPT‑3 language models](https://openai.com/index/gpt-3-apps/) which can be coaxed to perform natural language tasks using carefully engineered text prompts. But these models can also generate outputs that are untruthful, toxic, or reflect harmful sentiments. This is in part because GPT‑3 is trained to predict the next word on a large dataset of Internet text, rather than to safely perform the language task that the user wants. In other words, these models aren’t *aligned* with their users.

To make our models safer, more helpful, and more aligned, we use an existing technique called [reinforcement learning from human feedback (RLHF)](https://openai.com/index/learning-from-human-preferences/). On prompts submitted by our customers to the API,<sup>[A](https://openai.com#citation-bottom-A)</sup> our labelers provide demonstrations of the desired model behavior, and rank several outputs from our models. We then use this data to fine-tune GPT‑3.

The resulting InstructGPT models are much better at following instructions than GPT‑3. They also make up facts less often, and show small decreases in toxic output generation. Our labelers prefer outputs from our 1.3B InstructGPT model over outputs from a 175B GPT‑3 model, despite having more than 100x fewer parameters. At the same time, we show that we don’t have to compromise on GPT‑3’s capabilities, as measured by our model’s performance on academic NLP evaluations.

These InstructGPT models, which have been in beta on the API for more than a year, are now the default language models accessible on our API.<sup>[B](https://openai.com#citation-bottom-B)</sup> We believe that fine-tuning language models with humans in the loop is a powerful tool for improving their safety and reliability, and we will continue to push in this direction.

This is the first time our alignment research, which we’ve been [pursuing](https://openai.com/index/deep-reinforcement-learning-from-human-preferences/) for [several](https://openai.com/index/fine-tuning-gpt-2/) [years](https://openai.com/index/learning-to-summarize-with-human-feedback/),<sup>[1](https://openai.com#citation-bottom-1), [2](https://openai.com#citation-bottom-2), [3](https://openai.com#citation-bottom-3)</sup> has been applied to our product. Our work is also related to recent research that fine-tunes language models to follow instructions using academic NLP datasets, notably FLAN<sup>[4](https://openai.com#citation-bottom-4)</sup> and T0.<sup>[5](https://openai.com#citation-bottom-5)</sup> A key motivation for our work is to increase helpfulness and truthfulness while mitigating the harms and biases of language models.<sup>[6](https://openai.com#citation-bottom-6), [7](https://openai.com#citation-bottom-7), [8](https://openai.com#citation-bottom-8), [9](https://openai.com#citation-bottom-9), [10](https://openai.com#citation-bottom-10)</sup> Some of [our previous research](https://openai.com/index/improving-language-model-behavior/) in this direction found that we can reduce harmful outputs by fine-tuning on a small curated dataset of human demonstrations.<sup>[11](https://openai.com#citation-bottom-11)</sup> Other research has focused on filtering the pre-training dataset,<sup>[12](https://openai.com#citation-bottom-12)</sup> safety-specific control tokens,<sup>[13](https://openai.com#citation-bottom-13), [14](https://openai.com#citation-bottom-14)</sup> or steering model generations.<sup>[15](https://openai.com#citation-bottom-15), [16](https://openai.com#citation-bottom-16)</sup> We are exploring these ideas and others in our ongoing alignment research.

## Results

We first evaluate how well outputs from InstructGPT follow user instructions, by having labelers compare its outputs to those from GPT‑3. We find that InstructGPT models are significantly preferred on prompts submitted to both the InstructGPT and GPT‑3 models on the API. This holds true when we add a prefix to the GPT‑3 prompt so that it enters an “instruction-following mode.”

Quality ratings of model outputs on a 1–7 scale (y-axis), for various model sizes (x-axis), on prompts submitted to InstructGPT models on our API. InstructGPT outputs are given much higher scores by our labelers than outputs from GPT‑3 with a few-shot prompt and without, as well as models fine-tuned with supervised learning. We find similar results for prompts submitted to GPT‑3 models on the API.

To measure the safety of our models, we primarily use a suite of existing metrics on publicly available datasets. Compared to GPT‑3, InstructGPT produces fewer imitative falsehoods (according to TruthfulQA<sup>[17](https://openai.com#citation-bottom-17)</sup>) and are less toxic (according to RealToxicityPrompts<sup>[18](https://openai.com#citation-bottom-18)</sup>). We also conduct human evaluations on our API prompt distribution, and find that InstructGPT makes up facts (“hallucinates”) less often, and generates more appropriate outputs.[C](https://openai.com#citation-bottom-C)

## Methods

![Diagram showing three-step methodology to train InstructGPT models.](https://images.ctfassets.net/kftzwdyauwt9/12CHOYcRkqSuwzxRp46fZD/928a06fd1dae351a8edcf6c82fbda72e/Methods_Diagram_light_mode.jpg?w=3840&q=90&fm=webp)

To train InstructGPT models, our core technique is [reinforcement learning from human feedback (RLHF)](https://openai.com/index/deep-reinforcement-learning-from-human-preferences/), a method we helped pioneer in our earlier alignment research. This technique uses human preferences as a reward signal to fine-tune our models, which is important as the safety and alignment problems we are aiming to solve are complex and subjective, and aren’t fully captured by simple automatic metrics.

We first collect a dataset of human-written demonstrations on prompts submitted to our API, and use this to train our supervised learning baselines. Next, we collect a dataset of human-labeled comparisons between two model outputs on a larger set of API prompts. We then train a reward model (RM) on this dataset to predict which output our labelers would prefer. Finally, we use this RM as a reward function and fine-tune our GPT‑3 policy to maximize this reward using the [PPO algorithm](https://openai.com/index/openai-baselines-ppo/).

One way of thinking about this process is that it “unlocks” capabilities that GPT‑3 already had, but were difficult to elicit through prompt engineering alone: this is because our training procedure has a limited ability to teach the model new capabilities relative to what is learned during pretraining, since it uses less than 2% of the compute and data relative to model pretraining.

A limitation of this approach is that it introduces an “alignment tax”: aligning the models only on customer tasks can make their performance worse on some other academic NLP tasks. This is undesirable since, if our alignment techniques make models worse on tasks that people care about, they’re less likely to be adopted in practice. We’ve found a simple algorithmic change that minimizes this alignment tax: during RL fine-tuning we mix in a small fraction of the original data used to train GPT‑3, and train on this data using the normal log likelihood maximization.<sup>[D](https://openai.com#citation-bottom-D)</sup> This roughly maintains performance on safety and human preferences, while mitigating performance decreases on academic tasks, and in several cases even surpassing the GPT‑3 baseline.

## Generalizing to broader preferences

Our procedure aligns our models’ behavior with the preferences of our labelers, who directly produce the data used to train our models, and us researchers, who provide guidance to labelers through written instructions, direct feedback on specific examples, and informal conversations. It is also influenced by our customers and the preferences implicit in our API policies. We selected labelers who performed well on a screening test for aptitude in identifying and responding to sensitive prompts. However, these different sources of influence on the data do not guarantee our models are aligned to the preferences of any broader group.

We conducted two experiments to investigate this. First, we evaluate GPT‑3 and InstructGPT using held-out labelers<sup>[E](https://openai.com#citation-bottom-E)</sup> who did not produce any of the training data, and found that these labelers prefer outputs from the InstructGPT models at about the same rate as our training labelers. Second, we train reward models on data from a subset of our labelers, and find that they generalize well to predicting the preferences of a different subset of labelers. This suggests that our models haven’t solely overfit to the preferences of our training labelers. However, more work is needed to study how these models perform on broader groups of users, and how they perform on inputs where humans disagree about the desired behavior.

## Limitations

Despite making significant progress, our InstructGPT models are far from fully aligned or fully safe; they still generate toxic or biased outputs, make up facts, and generate sexual and violent content without explicit prompting. But the safety of a machine learning system depends not only on the behavior of the underlying models, but also on how these models are deployed. To support the safety of our API, we will continue to [review potential applications(opens in a new window)](https://beta.openai.com/docs/usage-guidelines/use-case-guidelines) before they go live, provide content filters for detecting unsafe completions, and monitor for misuse.

A byproduct of training our models to follow user instructions is that they may become more susceptible to misuse if instructed to produce unsafe outputs. Solving this requires our models to refuse certain instructions; doing this reliably is an important open research problem that we are excited to tackle.

Further, in many cases aligning to the average labeler preference may not be desirable. For example, when generating text that disproportionately affects a minority group, the preferences of that group should be weighted more heavily. Right now, InstructGPT is trained to follow instructions in English; thus, it is biased towards the cultural values of English-speaking people. We are conducting research into understanding the differences and disagreements between labelers’ preferences so we can condition our models on the values of more specific populations. More generally, aligning model outputs to the values of specific humans introduces difficult choices with societal implications, and ultimately we must establish responsible, inclusive processes for making these decisions.

## Next steps

This is the first application of our alignment research to our product. Our results show that these techniques are effective at significantly improving the alignment of general-purpose AI systems with human intentions. However, this is just the beginning: we will keep pushing these techniques to improve the alignment of our current and future models towards language tools that are safe and helpful to humans.

*If you’re interested in these research directions, we’re hiring*(opens in a new window)*!*

## Footnotes

1. A
2. B
3. C We also measure several other dimensions of potentially harmful outputs on our API distribution: whether the outputs contain sexual or violent content, denigrate a protected class, or encourage abuse. We find that InstructGPT doesn’t improve significantly over GPT-3 on these metrics; the incidence rate is equally low for both models.
4. D
5. E

## References

1. 1
2. 2
3. 3
4. 4
5. 5
6. 6
7. 7
8. 8
9. 9
10. 10
11. 11
12. 12
13. 13
14. 14
15. 15
16. 16
17. 17
18. 18
19. 19
20. 20

## Authors

## Acknowledgments

We’d like to thank our paper co-authors: Long Ouyang, Jeff Wu, Roger Jiang, Diogo Almeida, Carroll Wainwright, Pamela Mishkin, Chong Zhang, Sandhini Agarwal, Katarina Slama, Alex Ray, John Schulman, Jacob Hilton, Fraser Kelton, Luke Miller, Maddie Simens, Amanda Askell, Peter Welinder, and Paul Christiano, along with everyone who provided feedback on the paper and blog post. We’d also like to thank the Comms team for their guidance and assistance, including Steve Dowling, Hannah Wong, Elie Georges, Alper Ercetin, Jared Salzano, Allan Diego, and Justin Jay Wang. Finally, we’d like to thank our labelers, without whom this project would not have been possible.

## Related articles

[View all](https://openai.com/news/)
