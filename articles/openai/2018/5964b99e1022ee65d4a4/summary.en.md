---
article_id: 5964b99e1022ee65d4a4
source_content_hash: 82a37287fc7bfb1df945ecf5f05de47cab692a5046b47cbc583d8e1a930dcc02
source_summary_hash: 9de885f3fa05864541b305b2d9faacf43732b16d117519d558c4f71f15979d9f
generated_at: '2026-11-13T15:53:28+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: The subjects given examples from the teacher had an average
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:13+00:00'
  input_hash: 6b54e37db04a7f63382d92f56323f6398e5778f987f18ee1640ce16590de20a3
---

# Learning Interpretable Teaching Examples Through Staged Training

The report studies how neural teachers can select examples humans understand, arguing that joint teacher–student optimization can produce arbitrary codes and proposing best-response training: first train the student on randomly sampled concept examples, then freeze it while training the teacher to select or generate examples; both use recurrent neural networks to process example sequences, and interpretability is assessed through agreement with intuitive human strategies and human learning outcomes. Across rectangle boundaries, bimodal distributions, Boolean attributes, and hierarchical concepts, teachers learned to select opposite corners, the two peaks, examples sharing only necessary attributes, and leaf examples whose lowest common ancestor is the target concept, respectively; strategy agreement on the Boolean task was 87%, versus 36% for random selection and 0% for joint training, and reached 100% on each of three ImageNet subtrees, versus at most 20% for joint training. In human experiments, average bimodal-concept identification accuracy among 60 participants rose from 8% with random examples to 18% with teacher examples, while Boolean classification accuracy among 80 participants rose from 71% to 76%, with both differences reported as p<0.001; absolute performance on the former remained low, and the report suggests that differences between human and network priors about concept structure may limit teaching transfer.

## Practical use

The work provides training baselines for teaching-example selection and agent communication, showing how to assess interpretability through both strategy agreement and human learning outcomes. It also supports studying how the assumption of a fixed learner affects example design.

## Evidence and limitations

Evidence comes from four controlled concept tasks, with human experiments covering only two and no comparison of the human teaching effectiveness of jointly trained examples; agreement with intuitive strategies does not establish general interpretability. Additional best-response rounds did not further improve interpretability, and more complex teaching and communication settings remain untested.

[Source](https://arxiv.org/pdf/1711.00694)
