---
article_id: 817c471ccd2000378f7d
source_content_hash: 78482641c9944b82bebd7bc3e2145d2f843aee97d8d6ebe8c7fc09a72af797dd
source_summary_hash: 97923ef443ca5a16c1163a485126e43e1936e25ba84bff536d5cc97c5dc1a079
generated_at: '2026-11-16T12:41:52+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: estimate the size of the export, and then choose to proceed
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:53+00:00'
  input_hash: 6a11ae59780a13783eadaa628d658ad015803b444049c5499736e7b2b703b754
---

# Use the Count API to Estimate Vault API Export Sizes

The blog announced a Count API added to the Vault API, showing the number of messages, files, or other data items matching a search query. Admins can use the count to estimate export size and decide whether to proceed with the export or adjust the query to retrieve fewer items, reducing the likelihood of export errors due to size. The feature targets admins with no end-user impact.

## Practical use

Admins can assess query scale via the Count API before running a Vault export to avoid failed exports; official documentation provides the API reference and an example.

## Evidence and limitations

A launch note; gradual rollout started October 15, 2020, and the feature applies only to editions with the Vault add-on license, not to Essentials, Business Starter, Business Standard, or G Suite Education customers.

[Source](https://workspaceupdates.googleblog.com/2020/10/vault-count-api-estimate-size.html)
