# Emergence of Grounded, Compositional Language in Multi-Agent Cooperation

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/2f1d35067ac0a0feec5b9203a6a8c4caa7354156b940135e7c1eafeef853364c.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2018-07-24

The report studies how cooperation encourages compositional language in a two-dimensional physics simulation: agents share a policy and reward but have individual goals hidden from other members, and complete tasks through movement, gaze, and discrete symbols without human corpora or predefined symbol meanings. Agents and environmental dynamics form a differentiable system trained jointly for actions and communication through backpropagation through time, with Gumbel-Softmax for discrete symbols, shared modules, recurrent memory, and pooling to accommodate varying numbers of agents and landmarks; an auxiliary goal-prediction reward supports learning, while a Dirichlet-process vocabulary penalty encourages reuse of a small vocabulary within 20 candidate symbols. Learned symbols separately represent actions, landmark colors, and agent identities, with contextually redundant information omitted, and test physical reward is −0.392 with communication versus −0.920 without it; examples in unseen configurations include ignoring distractors of new colors and moving toward the center of same-colored landmarks, while disabling symbolic communication leads agents to use gaze pointing, leading, or direct pushing depending on available perception, showing that communication strategies depend on environmental and action constraints.

## Practical use

The work can inform task design, communication costs, and vocabulary constraints in multi-agent communication research. Its separate observations of symbol meaning, compositional reuse, environmental changes, and nonlinguistic cooperation also provide evaluation ideas.

## Evidence and limitations

Results are confined to simplified cooperative simulations with few action categories and depend on differentiable dynamics and structured observations. Vocabulary penalties and multitask training help guide compositionality, while generalization to unseen configurations is demonstrated mainly through behavioral examples rather than evidence of human language understanding, human collaboration, or a general mechanism for language origins.

[Source](https://arxiv.org/pdf/1703.04908)
