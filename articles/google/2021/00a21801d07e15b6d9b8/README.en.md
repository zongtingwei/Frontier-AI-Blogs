# Google Meet Adds TLS Network Support

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-06-16

The blog introduces a Google Meet network option using TLS over port 443. Meet encapsulates SRTP in TLS to improve compatibility with network environments that do not support SRTP over port 443; the capability was initially available on the web, with mobile support planned later. Organizations using deep packet inspection on port 443 were instructed to allow the relevant user SNIs, while Workspace and non-Workspace traffic used the fixed or temporary IP ranges described in the blog.

## Practical use

Network administrators can use this information to adjust firewall, DPI, and allowlist settings so Meet calls can connect in restricted network environments.

## Evidence and limitations

The announcement says existing Meet users generally require no changes, and mobile support was not yet available at that time. The IP ranges, SNI requirements, and rollout timing are deployment details from that announcement and do not confirm current configuration.

[Source](https://workspaceupdates.googleblog.com/2021/06/tls-support-for-google-meet.html)
