# Improved meeting quality when joining on virtual machines

Source: https://workspaceupdates.googleblog.com/2022/11/improved-meeting-quality-for-virtual-machines.html

### What’s changing

If you use a Virtual Desktop Interface (VDI) such as Citrix or VMWare to join Google Meet calls, you’ll notice an increase in video and audio quality. Meet will now detect whether you’re joining from a VDI and automatically adjust for the best performance. This optimization will also help cut down on the demand put on your VDIs, such as CPU, GPU, and memory usage, helping improve meeting quality and overall performance.

### Getting started

- **Admins:** Ensure Google Meet can detect that it’s running inside a virtual machine (VM) by enabling the Enterprise Hardware Platform API policy in Chrome. Visit the [API page](https://chromeenterprise.google/policies/?policy=EnterpriseHardwarePlatformAPIEnabled) and the Help Center to learn more about how to [set Chrome policies for users or browsers](https://support.google.com/a/answer/2657289) and [use VDIs with Google Meet](https://support.google.com/a/answer/1279090?hl=en#zippy=%2Cusing-vdi).
- **End users:** There is no end user action required — Google Meet will automatically optimize your experience when using a VDI.

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on November 30, 2022

### Availability

- Available to all Google Workspace customers, as well as legacy G Suite Basic and Business customers
