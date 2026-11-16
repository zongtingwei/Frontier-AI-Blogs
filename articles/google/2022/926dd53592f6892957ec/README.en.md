# RT-1 Learns Multiple Tasks from Shared Robot Demonstrations

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-12-13

The blog introduced Robotics Transformer, or RT-1, trained on 130,000 human-operated demonstrations collected with 13 Everyday Robots helper robots across more than 700 task types, using images and corresponding actions to learn subsequent behavior. Google reported a 97% success rate across more than 700 tasks and generalization to new tasks, objects, and environments; combining data from different robot types nearly doubled the model’s ability to generalize to a new scene. The team also announced plans at the time to open-source RT-1 to support further robot learning research.

## Practical use

The article provides a reference for studying multitask robot policies through shared demonstrations and Transformer modeling, and suggests testing behavior transfer by combining data across robots.

## Evidence and limitations

These results came from the reported research evaluations; the blog did not detail test distributions, the definition of the generalization metric, or error ranges, so they do not establish success rates in arbitrary real-world environments. The robots did not communicate directly: learning from one another meant combining datasets and transferring behaviors.

[Source](https://blog.google/innovation-and-ai/products/helping-robots-learn-from-each-other)
