# Mobility best practice in connected workspaces: tiered access at Google

Source: https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/mobility-best-practice-connected-workspaces-tiered-access-google

# Mobility best practice in connected workspaces: tiered access at Google

![Article's hero media](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/Tiered-cropped.width-200.format-webp.webp) 

How does Google manage its own devices? With a huge range of devices on multiple platforms used by over 61,000 employees, it’s no small feat.

Google’s Technical Infrastructure organization is tasked with protecting employees against sophisticated adversaries, while ensuring that corporate security practices do not interfere with Google’s culture of innovation, freedom and flexibility. It accomplishes this with a tiered access security model that categorizes corporate services and devices into trust tiers to determine access.

Today, we are [sharing details about our tiered access approach](https://lp.google-mkto.com/rs/248-TPC-286/images/eBook%202%20-%20Tiered%20Access_v5%20-%20Google%20Cloud%20Branding.pdf) so that IT admins can use it to deploy devices in their organizations.

In contrast to traditional security models, tiered access looks at a wide range of variables to make granular decisions regarding access. These variables go beyond simple user authentications—for example, device state, group permissions and required level of trust for a particular employee role are all taken into account.

First, internal services are associated with a trust tier according to the sensitivity of the data. A service can have one minimum trust tier or a more granular model of access where components and/or capabilities (e.g. read or write access) have different minimum trust tiers based on risk.
![How Google Uses Tiered Access to Secure Devices](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/chrome_enterprise_tiered_access_1.width-100.format-webp.webp) 

Second, as resource requests are made from devices, user credentials are verified and the state of the device is queried to assess its risk profile. On successful user verification, access to services is granted only if the assessed risk profile of the device matches the required trust tier.

When implementing tiered access, there are three main components to consider:

- Client base and data sources: what is the composition of your organization’s fleet of devices and what data do you have about them?

- Access intelligence and gateways: what technology can you use to evaluate a set of policies and make access decisions? How close to when some attempts to access information can these decisions be made?

- Services to be accessed: what services need access controls and how will you classify the sensitivity of those services?

For Google, tiered access is a powerful tool that goes hand in hand with a larger project called [BeyondCorp](https://cloud.google.com/beyondcorp/), which challenges the traditional security assumptions that private or “internal” IP addresses represented a “more trusted” device than those coming from the internet, and is now available as a GCP service called [Identity-Aware Proxy (IAP)](https://cloud.google.com/iap/).

To learn more about taking a similarly dynamic, flexible approach to security when planning device deployments, check out the [second edition in Google Cloud’s best practice](https://lp.google-mkto.com/rs/248-TPC-286/images/eBook%202%20-%20Tiered%20Access_v5%20-%20Google%20Cloud%20Branding.pdf) series, which shares recommendations for IT decision-makers deploying Android and Chrome devices.
