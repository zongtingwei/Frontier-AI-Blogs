# Google Apps adds 2048-bit DKIM keys to combat message spoofing

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2016.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2016-05-11

The blog announces that Google Apps customers can now digitally sign messages with 2048-bit DKIM keys and recommends making this the standard for all email sent from their domains. It notes DKIM has been available to admins since 2011, letting recipient servers verify messages truly come from the domain and haven't been altered, while reducing the chance of being caught in spam filters; as spoofers' tools have grown more powerful, 1024-bit keys are no longer as secure.

## Practical use

Admins can follow the post's recommendations: set up 2048-bit DKIM in the Admin console if not yet using DKIM, or check with their DNS provider for 2048-bit support before upgrading from 1024-bit keys, strengthening anti-spoofing protection for domain email.

## Evidence and limitations

This is a 2016 announcement; some domain registrars did not yet support 2048-bit DKIM keys at the time, and those domains could still sign with 1024-bit keys via a drop-down option.

[Source](https://workspaceupdates.googleblog.com/2016/05/getting-rid-of-spoofers-digitally-sign.html)
