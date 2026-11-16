# Set up sharing boundaries for Google Drive with unified data protection rules

Source: https://workspaceupdates.googleblog.com/2026/09/set-up-sharing-boundaries-for-google-Drive-with-unified-data-protection-rules.html

We’re introducing a new capability that allows Google Workspace administrators to configure audience sharing and sensitivity-based data conditions in a single, unified rule. This unified rule flow helps organizations elevate their security posture to proactively mitigate insider risks, prevent data exfiltration, and safely unblock collaboration for high-sensitivity environments.

Previously, administrators managed user/group-based sharing controls with [trust rules](https://knowledge.workspace.google.com/admin/security/create-and-manage-trust-rules-for-drive-sharing) and [data loss prevention](https://knowledge.workspace.google.com/admin/security/create-dlp-for-drive-rules-and-custom-content-detectors) (DLP) policies separately for Google Drive. With this launch, admins can now build granular, content-aware sharing boundaries that can evaluate data sensitivity (with classification labels or DLP conditions) and the audience with whom the data is being shared using trust rules criteria (such as organizational units, groups, or domains).

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhIPABe_f_9iSNgFWJ6AYOWa9NtVamX3mnRXx3zGm9VcV4-s3AthVLny5eI25o7ZeBXVhFJigszyVqhfsOWSUQon97shnFzg8siHi_LomsVoz-ZoMMIwaLWjvASZMSBCv_0yrLrYTcQMn798OCogAALijTLGxo5clMeDWwYnBlsUiyR9ARF19unuHk5QKY/w640-h360/Set%20up%20sharing%20boundaries%20for%20Google%20Drive%20with%20unified%20data%20protection%20rules%20-%206961.gif) | 
| New granular admin policies that prevent sharing between audiences based on data sensitivity | 

**Additional details**

The feature supports three audience restriction options:

- Block sharing with all external users: Prevents any file meeting the content criteria from being shared outside the organization
- Block all internal and external sharing, except with specific users (Allowlist): Restricts access to a curated list of trusted internal organizational units (OUs), groups, or external domains
- Block sharing with specific users (Denylist): Explicitly blocks sharing with specific internal organizational units, groups, or external parties (such as vendors or contractors) while permitting sharing with everyone else

### Getting started

- **Admins:** When configuring data protection rules in the Admin console, admins should select Google Drive as the app and the “block sharing” option to use this functionality. Visit the Help Center to [learn more](https://knowledge.workspace.google.com/admin/security/set-up-sharing-boundaries-in-data-protection-rules).
- **End users:** There is no end user setting for this feature.

### Rollout pace

- [Rapid Release and Scheduled Release domains:](https://knowledge.workspace.google.com/admin/releases/choose-when-users-get-new-features) Gradual rollout (up to 15 days for feature visibility) starting on September 14, 2026

### Availability

- **Enterprise:** Enterprise Standard and Plus
- **Education:** Education Standard and Plus
- **Other Editions:** Enterprise Essentials; Frontline Standard and Plus

### Resources

- Google Workspace Admin Help: [Set up sharing boundaries in data protection rules](https://www.google.com/url?q=https://knowledge.workspace.google.com/admin/security/set-up-sharing-boundaries-in-data-protection-rules&sa=D&source=docs&ust=1787096697842241&usg=AOvVaw3gIioBVy4WKMssI8rUZ5i8)
