# Accelerate validation of Google Meet eCDN configuration at scale with Silent Test Mode

Source: https://workspaceupdates.googleblog.com/2025/12/validate-meet-ecdn-configuration-silent-test.html

### What’s changing

We are introducing Silent Test mode, a new offering that lets you run a large-scale eCDN (Enterprise Content Delivery Network) test with your users and devices, across your entire network, while minimizing any risk of impacting the viewer experience.

Google Meet eCDN provides peer-assisted media delivery for Meet live streams, saving up to 95% of the original bandwidth. To optimize bandwidth savings, administrators may want to fine-tune peering policies and custom rules to match their network topology. Silent Test is a risk-minimizing mode that helps admins validate those configurations by running large-scale eCDN tests with real user profiles and devices across large or global networks.

When Silent Test mode is turned on, Meet eCDN will run in a full simulation mode during large meetings and live streams. Live stream clients collect and report real-world data and statistics on how peer-based delivery through eCDN would perform, while showing viewers media that is directly served from Google's servers. This allows admins to quickly and with low risk test various configuration options.

In Silent Test mode clients will:

- Stream media directly from Google's servers and use it for viewer playback
- Discover and connect to peers to form Peering Groups
- Operate in their client role (Root, Leaf or Branch) in a full P2P topology
- Exchange actual media for simulation purposes and to generate real-world network load
- Report back any connectivity bandwidth issues between peers
- Collect all statistics in Meet Quality Tool and clearly mark metrics from Silent Tests

### Getting started

- **Admins:** This feature will be OFF by default. Visit the Help Center to learn more about [how to turn on Silent Test Mode](https://support.google.com/a/answer/16727795). Complete the initial setup for Meet eCDN before turning on Silent Test mode. Learn more about [how to set up Meet eCDN](https://support.google.com/a/answer/14763379).
- **End users:** There is no end user setting for this feature.

![Accelerate validation of Google Meet eCDN configuration at scale with Silent Test Mode](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgIxkR3NARvY5EcEZHUOQYbPuZ8r-sdmd8wMAeyVV84jKRk1RkcftUABrqHYEdh838IbPKNciSLPBa0STOCURzf0NkthZCbLG4XPfisDk6D8ABnH_xkLwqUHyKSaKECp_ZAiLE4SIMz2AkTK-hMbEBVzQIp7VpyS8tV-aUg9YIeKcuoAglcQrRCQ6s1F9VX/s16000/Accelerate%20validation%20of%20Google%20Meet%20eCDN.png)

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) started December 15, 2025

### Availability

Available for Google Workspace editions that allow live streams to be hosted:

- Enterprise Standard and Plus
- Enterprise Essentials Plus
- Education Plus

### Resources

- Google Workspace Admin Help: [Test Meet eCDN large-scale configurations to optimize bandwidth](https://support.google.com/a/answer/16727795)
