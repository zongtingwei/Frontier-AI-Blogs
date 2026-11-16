# Configure Google Meet hardware devices to trust private certificate authorities

Source: https://workspaceupdates.googleblog.com/2025/01/private-certificate-authorities-for-google-meet-hardware-devices.html

### What’s changing

Google Meet hardware devices can now trust HTTPS certificates signed by a private certificate authority (CA). This simplifies the process of setting up and managing third-party user control interfaces (UCIs), especially in high impact meeting spaces with systems like Q-SYS.

Previously, you had to get certificates signed by a public CA to enable Google Meet hardware touch controllers to load third-party UCIs. This process was often time-consuming and expensive, and required frequent renewals.

Now, Google Meet hardware devices can trust certificates signed by a private certificate authority, enabling them to securely load a third-party room control system's UCI. This gives you more control over your network security and eliminates the costs and complexities associated with public certificate signing.

### Getting started

- **Admins:** Visit the Help Center to learn more about [setting up an HTTPS certificate authority](https://support.google.com/chrome/a/answer/6342302) and [setting up a 3rd-party control system](https://support.google.com/a/answer/11560923?sjid=12786282112874325843-NA).

![](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj96wzPgsw-0Xmc6YXTP5SOrMCL0-SFhTk9f8mceMB4e4g3XuWP_Kjv2s-X6dDMOF85ORMJRMwybrd01R9611P7FgDz50Q0SH9yRAedN8R0g3d3B6DAXfVwh75JqZp3axskpEqwQqnV_IaRNjbq606ToEVCZNPOrU_SXGi5b-qcUBp5CA8wEmQbZ-Fz-7Y/s16000/unnamed%20(6).png>)

*Admin console >Menu > Devices > Networks > Certificates*

- **End users:** There is no end user impact or action required.

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility)  starting on January 23, 2025

### Availability

- Available to all Google Workspace customers with Google Meet hardware devices
- Please note that Android devices aren’t supported yet.
