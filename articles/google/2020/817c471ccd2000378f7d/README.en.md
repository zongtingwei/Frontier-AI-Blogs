# Use the Count API to Estimate Vault API Export Sizes

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-10-15

The blog announced a Count API added to the Vault API, showing the number of messages, files, or other data items matching a search query. Admins can use the count to estimate export size and decide whether to proceed with the export or adjust the query to retrieve fewer items, reducing the likelihood of export errors due to size. The feature targets admins with no end-user impact.

## Practical use

Admins can assess query scale via the Count API before running a Vault export to avoid failed exports; official documentation provides the API reference and an example.

## Evidence and limitations

A launch note; gradual rollout started October 15, 2020, and the feature applies only to editions with the Vault add-on license, not to Essentials, Business Starter, Business Standard, or G Suite Education customers.

[Source](https://workspaceupdates.googleblog.com/2020/10/vault-count-api-estimate-size.html)
