# Hosted S/MIME adds controls for uploading Root Certificate Authorities

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-09-22

The blog announces that Gmail's Hosted S/MIME solution now lets administrators upload additional root certificates to trust from within the Admin console. Previously, certificates had to come from trusted root CAs meeting strict guidelines, and non-compliant recipients appeared as not trusted and could not receive encrypted messages. Uploading additional certificates removes the not-trusted indicator, though Google recommends evaluating current certificate best practices.

## Practical use

Enterprise email admins can learn how to upload trusted root certificates in the Admin console to extend S/MIME encrypted messaging to more recipients.

## Evidence and limitations

Limited to G Suite Enterprise customers at the time; accepting additional root certificates only removes the not-trusted indicator and does not necessarily equal security best practice; full rollout takes 1–3 days for feature visibility.

[Source](https://workspaceupdates.googleblog.com/2017/09/hosted-smime-now-supports-root-certificate-authorities.html)
