# Simpler client certificate management on Chrome devices

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2014.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2014-09-04

The blog announces an easy way to provision and manage client certificates across a fleet of Chrome devices, for organizations requiring certificates for EAP-TLS 802.1x WLAN or wired networks and mutual TLS protected web resources. Google is providing an API so extensions can support a variety of enrollment protocols and workflows, while ensuring the private key is TPM backed and never leaves the device. The extension and EAP-TLS network configuration can be pushed via the Admin console.

## Practical use

IT admins can learn how to deploy client certificates and EAP-TLS network configurations at scale via the Admin console, plus the extension API enrollment workflows.

## Evidence and limitations

The TPM-backed private key guarantee reflects the September 2014 official report; the supported enrollment protocols are not listed in the blog.

[Source](https://workspaceupdates.googleblog.com/2014/09/managing-client-certificates-on-chrome.html)
