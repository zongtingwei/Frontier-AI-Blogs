# Google to disable SSLv3 and RC4 support for Gmail SMTP after June 16, 2016

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2016.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2016-05-16

The blog announces that Google will disable SSLv3 and RC4 support on its SMTP servers and Gmail's web servers after June 16, 2016. Citing IETF documents, it notes that SSLv3 has been obsolete for over 16 years and RC4 is subject to multiple attacks, with both formally barred from use. After the change, servers sending mail via SSLv3 and RC4 will no longer be able to exchange mail with Google's SMTP servers.

## Practical use

Admins can use this to identify systems still on the old protocols—such as inbound/outbound gateways, third-party emailers, and SMTP relay setups—and follow the Security Blog's suggested actions to move to modern TLS configurations.

## Evidence and limitations

This is a 2016 announcement targeting Google Apps environments at the time; most Google Apps organizations had already stopped using the old protocols, and specific migration steps require the linked Security Blog post.

[Source](https://workspaceupdates.googleblog.com/2016/05/disabling-support-for-sslv3-and-rc4-for.html)
