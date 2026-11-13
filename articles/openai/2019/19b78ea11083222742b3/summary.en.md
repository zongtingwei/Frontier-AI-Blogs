---
article_id: 19b78ea11083222742b3
source_content_hash: e9077869837437aa620d6e566bf0a6962e0b1f84a341a226327816de877bad67
source_summary_hash: 6c87716f35c18781ffa7e66b48726a93beac2f0c0c212f52310b1d4e44d6f4fe
generated_at: '2026-11-13T10:53:17+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The peak occurs predictably at a “critical regime,” where the models
  are barely able to fit
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:54:58+00:00'
  input_hash: 1e69b17c3265fecc8b57bb12eb35d72b03d6813c65fc750dd2122818086229be
---

# Deep Double Descent

The article reports double descent in CNNs, ResNets, and Transformers: as model size or training duration increases, test error may first fall, then rise, then fall again, with the peak typically in the critical regime where models can barely fit the training set. Adding data shifts this threshold, so the paper's translation experiments show cases where using 4.5x more samples worsened test performance for some medium-sized models; the authors note appropriate regularization often avoids the phenomenon.

## Practical use

It helps explain non-monotonic performance after scaling models, adding data, or training longer, and supports jointly examining model capacity, training time, and regularization.

## Evidence and limitations

The results do not imply more data or larger models are generally harmful; the effect depends on the regime, label noise amplifies the peak, and the paper's mechanistic explanations of interpolation thresholds and SGD remain insufficiently verified intuitions.

[Source](https://openai.com/index/deep-double-descent)
