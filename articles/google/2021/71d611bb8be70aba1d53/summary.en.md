---
article_id: 71d611bb8be70aba1d53
source_content_hash: 72fe44deeefcbb51aadaf906c01fd2c2355e3c82b648cda19440e31895fabaaf
source_summary_hash: 394940742ed3b0e57c04733a95d1246ae84ea72d8d9f5cf34c4796a72ef1afe9
generated_at: '2026-11-16T11:12:25+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: language modeling improves continuously as we increase the size of
  the
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:25+00:00'
  input_hash: d4e2cee90660ecf3570b45102e6b0edae70eff253266216a739360f956e61090
---

# RETRO: Improving Language Models by Retrieving from Trillions of Tokens

RETRO adds a text-retrieval database covering web pages, books, news, and code to a Transformer. Nearest-neighbor search returns similar passages and their continuations, while the model combines document-level self-attention with passage-level cross-attention to predict continuations. Language-modeling performance continued to improve as the retrieval database grew to 2 trillion tokens. In Pile experiments, the 7.5-billion-parameter RETRO outperformed the 175-billion-parameter Jurassic-1 on 10 of 16 datasets and the 280-billion-parameter Gopher on 9.

## Practical use

The work demonstrates retrieval as an alternative to simply increasing parameter counts, supporting research into model efficiency, factual continuation, prediction interpretability, and direct output interventions through changes to the retrieval database.

## Evidence and limitations

The results come from the reported Pile benchmarks and examples. RETRO did not lead on every dataset, and the findings do not guarantee that generated text will always be factual, on topic, or safe; safety intervention is presented only as a possible route.

[Source](https://deepmind.google/blog/improving-language-models-by-retrieving-from-trillions-of-tokens)
