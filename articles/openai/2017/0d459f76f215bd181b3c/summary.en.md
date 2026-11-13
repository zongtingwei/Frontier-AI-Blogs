---
article_id: 0d459f76f215bd181b3c
source_content_hash: 251adad9256df15b3cc096431b231dfa3af15ebc67791ac7d011b468236d06b3
source_summary_hash: 99d81f6d3579e25dbe69097ab5649ee80dd66a116415a668fee69e074272c3eb
generated_at: '2026-11-13T15:53:32+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: DNN misclassifies 84.24% of the adversarial examples crafted
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: 1672c5eb8d9817e164846a63d159517673963b168ecbacebc7b52ceb95a522c9
---

# Black-Box Adversarial Attacks on Machine Learning: Substitute Models, Transferability, and Defense Evaluation

The report examines black-box adversarial risk when only classification labels can be queried and the target's architecture, parameters, and training data are unknown: a local substitute is learned from a small initial input set and Jacobian-based synthetic data augmentation, then used to evaluate cross-model transfer across substitute architectures, perturbation methods, and query costs, emphasizing that substitute classification accuracy is distinct from transferability. In experiments on remote classifiers created under the authors' own accounts, MetaMind misclassifies 84.24% of adversarial MNIST examples, or 78.72% with handwritten seed examples; Amazon and Google models misclassify 96.19% and 88.94%, respectively, when substitute training uses 800 label queries, while local traffic-sign experiments yield transfer misclassification rates of 64.24%–69.03%. Defense evaluations show that defensive distillation can suppress direct gradient attacks yet remain vulnerable to substitute-based transfer, whereas training local models with larger perturbations substantially reduces these attacks; the report distinguishes gradient masking from actual robustness to bounded perturbations without establishing that all defenses fail.

## Practical use

The work informs classification-API security evaluations by examining label-only transfer risks, query budgets, and perturbation bounds together. It also distinguishes substitute accuracy, attack success against the substitute, and target misclassification rates, helping avoid treating failed direct gradient attacks as sufficient evidence of an effective defense.

## Evidence and limitations

Results concern services available at the time, author-created models, and MNIST and GTSRB image experiments, and do not establish vulnerabilities in current cloud services or attacks on real vehicles. Adversarial training on Google was only approximated, with a standard implementation evaluated separately on local models; gradient-correlation analysis offers an empirical explanation of transfer rather than a general theoretical proof.

[Source](https://arxiv.org/pdf/1602.02697)
