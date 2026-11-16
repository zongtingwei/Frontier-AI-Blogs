# Two new Hangouts Meet tools added to the Admin console

Source: https://workspaceupdates.googleblog.com/2019/01/two-new-hangouts-meet-tools-added.html

### What’s changing

We’re launching two new features in the Admin console to help G Suite admins better understand and manage the usage of Hangouts Meet within their organizations. Specifically, we’re adding:
- **Meet quality tool:** This tool gives quick and easy access to meeting information in your domain. With that information, you can better understand what happened in a meeting and what might have caused quality issues, significantly reducing troubleshooting time.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjRll9eqGIjihnWPB3Hw3XnbI4DoW8ziqon9TBjETUUE6pf1e7zwXvgUH52nuNbkrZQBbeREUTAXgAVmVyqnZ7JLQ_QFOvJhCjhZzkvz8MmrUty_996UEfsWJiEmfTZ4DoVFp_TIFSs56Q/s640/Meet+Quality.png)

- **Hangouts Meet activity logs:** Information about Meet usage and quality is now available to admins through Meet activity logs (in the Admin console under *Reports > Audit > Hangouts Meet*), enabling you both high level and detailed views on usage within your domain.

### Who’s impacted

Admins only
### Why you’d use it

**Meet quality tool:**Meet quality tool is designed to help you to troubleshoot your meetings. You can either look at one specific meeting or filter for a time frame, location, device or user. The data visible in Meet quality tool is available in the Hangouts Meet activity log (explained below) to enable further analysis.

**Hangouts Meet activity logs:**Each time a device or a user leaves a call, an "Activity event" that summarizes usage and quality is generated. The event includes information about the endpoint (such as device type, location, IP, identifier, or call rating), its usage (such as time sharing their video, screen sharing or audio) and network statistics (such as jitter, packet loss, or RTT). Learn more about the

[data available](https://support.google.com/a/answer/9186729)in the Help Center.

Hangouts Meet activity logs provides data to help better answer questions such as:

- ***Is video conferencing transforming my organization (and if so, how)?***
- *Which locations communicate actively and which locations are isolated?*
- *How many minutes of video conference (VC) are run every day/week for different groups of people?*
- *Does Meet help my organization work remotely?*
- *Analyze Hangouts Meet Hardware usage. How does it change over time or location?*
- ***How is my network performing and what is the impact it has on video quality for my users?***
- *How do users rate the quality of the calls on my domain? Does it vary over time or per location?*
- *How much bandwidth does Meet use overall and at a specific location?*

### How to get started

- **Admins**
- **Meet quality tool:** To use Meet quality tool you need to be a super admin or have the correct delegated admin privilege. Follow the instructions in the [Help Center](https://support.google.com/a/answer/9204857) to learn more about Meet quality tool access delegation.
- **Hangouts Meet activity log:** Visit the Admin console and go to *Reports > Audit > Hangouts Meet*. Here, you can export the data to your favorite analytical tool (using the Activity API or BigQuery for G Suite Enterprise customers) to answer specific questions you may have.

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjIy8z83TiMnSi5octhjn6_8fpSeUiv5f1HeuM1g0rjznv8pMQt8nRuAdzezZEbe8ADLn2xnGfDneCaAHhQ9f3Dj602kjlCinB7zLOZ7AbEoxM-wI5kEJ5lm0yfbF5ux2ctvVDvMF6vddM/s640/BigQueryExport.png) | 
| Export the data using BigQuery | 

- **End users:** No end user impact.

**Helpful links**

[Help Center: Troubleshoot meeting quality](https://support.google.com/a/answer/9204857)

[Help Center: Hangouts Meet audit log](https://support.google.com/a/answer/9186729)

### Availability

**[Rollout details](https://support.google.com/a/answer/172177)**

- Rapid Release domains: Full rollout (1-3 days) starting on January 22, 2019
- Scheduled Release domains: Full rollout (1-3 days) starting on January 22, 2019

**G Suite editions**

- Both the Meet quality tool and the Meet activity log are available to all G Suite editions.

**On/off by default?**

- This feature will be ON by default.

**Stay up to date with G Suite launches**
