# Fundamental device management brings basic coverage to all desktop computers

Source: https://workspaceupdates.googleblog.com/2019/10/fundamental-device-management-admin-controls-comprehensive.html

### What’s changing

With this launch, all desktop devices that log in to G Suite will get
[fundamental device management](https://support.google.com/a/answer/9453479)by default. This means that when a user logs in to G Suite through any browser on a Windows, Mac, Chrome, or Linux device, the device will be registered with endpoint management. This will happen automatically upon login and does not require any other user actions or software to be installed on the device.

When a device is registered with fundamental device management, admins can see the device type, operating system, first sync time, and last sync time in the Admin console. They can also sign the user out from that device.

This provides the basic benefits of device management without additional costs or requiring installation of agents or profiles. We’re also making enhancements to the filters available in the device list that will strengthen our

[endpoint verification](https://support.google.com/a/answer/9007320)and

[Context-Aware Access](https://support.google.com/a/answer/9275380)functionality. See more information below.

### Who’s impacted

Admins only
### Why you’d use it

Fundamental device management provides a base level of security to every desktop device that accesses G Suite data. The device data collected can help admins make more informed security and policy decisions about how to manage the devices in their organization. More specifically, the feature will help admins to:
- Get a clearer picture of all the devices that are accessing corporate data.
- Use more comprehensive data to analyze device access in the organization through reports and the [security center](https://gsuite.google.com/products/admin/security-center/). For example, you could use it to identify devices that require OS updates.
- Take remedial action to remotely sign out a user when a device is lost, stolen, or compromised.
- Improve [Context-Aware Access](https://gsuiteupdates.googleblog.com/2019/10/context-aware-access-available.html) controls. The device inventory will be more comprehensive, and admins can use a new “Exclude Endpoint Verification” filter, which will enable admins to see which devices would not be able to access G Suite when context-aware access is deployed.

### How to get started

- **Admins**: Use our Help Center to [find out more about fundamental device management](https://support.google.com/a/answer/9453479).
- **End users**: No action needed.

### Additional details


**Fundamental desktop management provides device information without apps or agents**

When fundamental device management is enabled, the admin will get information about a limited set of device properties: device type, device model, OS version, first sync, and last sync.

This will be visible in two places in the Admin console:

- The devices list found at *Admin console > Device management > Devices > Endpoints*.
- The audit section found at *Admin console > Reporting > Audit > Devices*.

Information about devices with fundamental device management will be listed alongside devices that use other agents to provide admins with details about devices accessing corporate data. Admins can filter the endpoint list by “Management Type” to see devices with a specific device management type, such as fundamental,

[endpoint verification](https://support.google.com/a/answer/9007320), or

[Drive File Stream](https://support.google.com/a/answer/7491144).

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi4v-JSdaAUUTAffMqDf-EkyaHvXTjQepo34BsvBvoC_ZN5_xmO_NPuKgOKTBauijZnKfEWx4b4Gmcs37FriKit_vXP7scG86FMJixNmqoZcy96HQJ_-6MCn2V0bC0G3d63KUopNz7L794/s640/devices+list+filter.png)

*You can filter for “Fundamental” managed devices at Admin console > Device management > Devices*

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjwzN0zJJ6HVaK1AqToC831T4_6WHby24aCU1gAIKTJ-y8iXXYfn8KnkPADe3aahLoHABPeK4kziIwOJjYV0omnQ-Y5Kx4CZPzfmN2D5gyyy6t0sHBE95pbkq1L7nR1xATr85Mj7_zTs04/s640/fundamental+device+management+device+page.png)

*A device page with information provided through fundamental device management*

**Limitations of fundamental device management and other endpoint verification options**

Fundamental device management is designed to be an agentless, lightweight information collection tool. Its goal is to provide a basic data set, which can help admins make some decisions and add some controls to devices accessing their data.

Google provides other services, which offer more detailed data and enable more comprehensive controls to admins, including

[endpoint verification](https://support.google.com/a/answer/9007320),

[Chrome device management](https://support.google.com/chrome/a/answer/1289314),

[Drive File Stream](https://support.google.com/a/answer/7491144), and

[Google Mobile Management](https://support.google.com/a/answer/7396025).

**New Endpoint Verification filter helps deploy Endpoint Verification and Context-Aware Access**

We’re also adding the ability to filter for devices without

[endpoint verification](https://support.google.com/a/answer/9007320)in the device list at

*Admin console > Device management > Devices*. This can help admins to identify devices which are accessing corporate data without endpoint verification, and see if they’d like to install endpoint verification on any of them. This can also improve the deployment of

[Context-Aware Access](https://gsuiteupdates.googleblog.com/2019/10/context-aware-access-available.html), which relies on Endpoint Verification. By seeing users and devices without Endpoint Verification installed, admins can identify and avoid potential user disruption before turning on Context-Aware Access.

### Helpful links

- [Help Center: About fundamental device management](https://support.google.com/a/answer/9453479)
- [Help Center: View laptop and desktop device details](https://support.google.com/a/answer/9560715)
- [Cloud Blog: Secure your organization with new endpoint management, intelligent access controls](https://cloud.google.com/blog/products/g-suite/help-secure-your-organization-with-new-endpoint-management-intelligent-access-controls)
- [G Suite Updates blog: Dynamic, context-aware access control for G Suite now generally available](https://gsuiteupdates.googleblog.com/2019/10/context-aware-access-available.html)

### Availability

**Rollout details**

- [Rapid and Scheduled Release domains](https://support.google.com/a/answer/172177):
- Extended rollout (longer than 15 days for feature visibility) starting on October 29, 2019.
- Rollout may not reach all domains until the end of 2020.
- When it reaches your domain, you’ll see the banner pictures below, and there will be a new “Management Type > Fundamental” filter option available in the endpoint devices list.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhu6ZhyR1gE3XL0vJh798YyXjL9Pwj4qH7DE9hDYQpGGbdCOLidF1cMqOq6AUu1-LoT5zj9Is0FrUMzJHUXb1c6tC7DN0QQYwkWu4j7TaD3gsfLP6YSrifDu132plz2cbFyfkSNsMF_UVk/s640/fundamental+device+management+banner.png)

*When the rollout reaches your domain, you’ll see this banner when you go to Admin console > Device management > Devices*

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgoaBWtJv6bmrRQPGqzKLaBam2F3TP1WJDoNJkcn3oySjyvWZVjlS4SGcAn53sAJo3K273D4HgKKKI_qtX7MgwMrThQF4vYN9awtGi-asizJ2oH3wiOrhSrctGQlciZsq87T_yR9uy-jaw/s320/fundamental+management+type+filter.png)

*When the rollout reaches your domain, you’ll see the “Fundamental” management type filter option at Admin Console > Device Management > Devices.*


**G Suite editions**

Available to all G Suite editions.

**On/off by default?**

This feature will be enabled by default.

**Stay up to date with G Suite launches**
