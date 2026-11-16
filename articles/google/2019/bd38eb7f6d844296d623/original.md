# Gmail making email more secure with MTA-STS standard

Source: https://workspaceupdates.googleblog.com/2019/04/gmail-making-email-more-secure-with-mta-sts.html

### What’s changing

[SMTP MTA Strict Transport Security (MTA-STS)](https://tools.ietf.org/html/rfc8461)is a new internet standard that improves email security by requiring authentication checks and good encryption for email in transit.

Gmail will start enforcing this standard in beta, which you can read more about on the

[Google Security blog](https://security.googleblog.com/2019/04/gmail-making-email-more-secure-with-mta.html). For G Suite admins:

1. Security health within the security center for G Suite will start including recommendations about MTA-STS policies for your domain.
2. G Suite admins can choose to set up MTA-STS policies and reporting for incoming mail in their DNS server. While admins could do this previously, it will become more impactful now that Gmail is enforcing the MTA-STS policies.

Use our Help Center to learn more about

[how to use the MTA-STS standard](https://support.google.com/a/answer/9261504).

### Who’s impacted

Admins only
### Why you’d use it

MTA-STS is a new internet standard that will increase email security by acting as a deterrent against pervasive monitoring of email traffic and protecting against man-in-the-middle attacks. You can make your email communications more secure by setting MTA-STS policies and ask the organizations with which you communicate to also set MTA-STS policies for their mail servers.
### How to get started

- **Admins**: Use our Help Center to [define MTA-STS policies for your domain](https://support.google.com/a/answer/9261504).
- **End users:** No action required.

### Additional details

**Option to set up a MTA-STS policy**

G Suite admins can choose to set up a policy for incoming mail with their DNS server. See the Help Center for details and instructions on

[how to set up an MTA-STS policy for your domain](https://support.google.com/a/answer/9261504).

**Possible email bouncebacks**

While we don’t anticipate significant increase in bouncebacks, there are two aspects of the new standard which could result in bouncebacks:

- TLS enforcement with certificate validation will prevent bad actors from intercepting emails in transit just like HTTPS does it for web traffic.If a bad actor tries to intercept the email, as Gmail enforces MTA-STS, it will now bounceback, preventing the intercept.
- As Gmail will honor policies set by servers you are sending mail to, there’s a possibility that they have misconfigured policies or their servers, and that we will not deliver emails as a result. In this case, users will get an email bounceback with details.

**New security center MTA-STS recommendations for your domain**

If you go to the security health section of the security center for G Suite (Admin Console > Security > Security Health, available to G Suite Enterprise and Enterprise for Education domains only) you’ll see a new “MTA-STA” suggestion. It will tell you whether you have a policy set up, as well as highlighting misconfigurations in policies.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEho-SJj04yIvLGKDwwCrWKjxljBaguZ3EvNB8P5XsdQXG3Ez8zcUMSqkKFiZRyo5U9AYE5-cPUtanSQTZFJQT6f53lPjM6Tp97YNzSj5-7O0Mo6CqWzywJ0q0ubHLy9cn83cMLik3VNBag/s640/MTA-STS.png)

### Helpful links

### Availability

**Rollout details**

- [Rapid Release domains:](https://support.google.com/a/answer/172177) Full rollout (1–3 days for feature visibility) starting on April 10, 2019
- [Scheduled Release domains](https://support.google.com/a/answer/172177): Full rollout (1–3 days for feature visibility) starting on April 10, 2019

**G Suite editions**

- All G Suite customers can define MTA-STS policies.
- MTA-STS policy suggestions in the security center are available to G Suite Enterprise and G Suite Enterprise for Education customers only.

**On/off by default?**

- MTA-STS policies for your domain will be OFF by default and can be enabled at the domain level.
- MTA-STS policy suggestions in the security center will be ON by default.


**Stay up to date with G Suite launches**
