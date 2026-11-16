# Set Context Aware Access policies for 1P & 3P applications to access Workspace APIs

Source: https://workspaceupdates.googleblog.com/2023/08/context-aware-access-policies-for-first-and-third-party-applications-workspace-apis.html

### What’s changing

Admins can now use context-aware access to block users' access to Workspace Applications via other Google (1st party) & non Google (3rd party) applications. With context-aware access, you can set different access levels to Workspace applications based on a user’s identity and the context of the request (location, device security status, IP address).

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEh82AEK8ebvY3n2A_KEPheB2tSKrVkhlKBQeFNlsxgWs76ztHXdbmGJ88dDGi0_aWl742xb0DBLrrwRaojKKzl-3-tY6fhVoYRq_ETEbq8xtIOAsNAFmOd6PP8cISF8CfCZXu6b6wSAm9mlIh5DT7Xg8jMXgJ85CI_z8C7Bb3OtQZF3sePJSi0KOMmw_IE/s16000/unnamed.png)

### Why it’s important

Context aware access for APIs will enable customer admins to extend existing user/device CAA context access controls to end users attempting to access Google Workspace Applications via other Google & Non Google applications. Extending these policies to APIs that request Google Workspace core data gives admins another layer of control and security and helps protect against data exfiltration.

### Getting started

- **Admins:** Visit the Help Center to learn more about [controlling which third-party & internal apps access Google Workspace data](https://support.google.com/a/answer/7281227#zippy=%2Cmanage-third-party-app-access-to-google-services-add-apps), [context-aware access](https://support.google.com/a/answer/9275380), [creating context-aware access levels](https://support.google.com/a/answer/9262032), and [assigning access levels to apps](https://support.google.com/a/answer/9261439).
- **End users:** There is no end user action required. You’ll see a blocked message if you’re attempting to access an app violating the context conditions specified by your admin.

### Rollout pace

- This feature is available now.

### Availability

- Available to Google Workspace Enterprise Standard, Enterprise Plus, Education Standard, Education Plus, and Cloud Identity Premium customers
