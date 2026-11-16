---
article_id: 926dd53592f6892957ec
source_content_hash: a8c2470f667a71fe6471e68de16c1b7a0c5e4648e8957af5196e61b845d34607
source_summary_hash: 5cbfd4a26d6ef1318082de628d65f90f070feab65d83f049f0238f1d1d3ccfc2
generated_at: '2026-11-16T11:21:50+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We did this by training a Transformer model on data collected from
  130,000 demonstrations
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:50+00:00'
  input_hash: a18cffe642175c121f139a66bd31f115be02726f84ff07508dfcc2235882f15e
---

# RT-1 Learns Multiple Tasks from Shared Robot Demonstrations

The blog introduced Robotics Transformer, or RT-1, trained on 130,000 human-operated demonstrations collected with 13 Everyday Robots helper robots across more than 700 task types, using images and corresponding actions to learn subsequent behavior. Google reported a 97% success rate across more than 700 tasks and generalization to new tasks, objects, and environments; combining data from different robot types nearly doubled the model’s ability to generalize to a new scene. The team also announced plans at the time to open-source RT-1 to support further robot learning research.

## Practical use

The article provides a reference for studying multitask robot policies through shared demonstrations and Transformer modeling, and suggests testing behavior transfer by combining data across robots.

## Evidence and limitations

These results came from the reported research evaluations; the blog did not detail test distributions, the definition of the generalization metric, or error ranges, so they do not establish success rates in arbitrary real-world environments. The robots did not communicate directly: learning from one another meant combining datasets and transferring behaviors.

[Source](https://blog.google/innovation-and-ai/products/helping-robots-learn-from-each-other)
