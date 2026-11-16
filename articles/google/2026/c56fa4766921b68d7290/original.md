# Now available in beta: Automatically apply client-side encryption (CSE) to confidential Docs, Sheets, Slides, and Drive files

Source: https://workspaceupdates.googleblog.com/2026/11/automatically-apply-client-side-encryption-to-confidential-Editors-and-Drive-files-now-available-in-Beta.html

November 5, 2026

# Now available in beta: Automatically apply client-side encryption (CSE) to confidential Docs, Sheets, Slides, and Drive files

Administrators can automatically apply client-side encryption (CSE) to control access to sensitive files across their organization using Policy-Based Enforcement, now available in beta.

Previously, end users were required to manually create encrypted copies of existing files and remember to delete the unencrypted originals. With Policy-Based Enforcement, CSE integrates directly with the Google Workspace Rules Engine, enabling admins to set up customizable rules that seamlessly layer onto existing data governance strategies and applies CSE to the most sensitive, private data.

Encryption is enforced “in place”, preserving the file’s original URL. This provides organizations with an authoritative, scalable control to protect critical data and satisfy rigorous compliance mandates, including ITAR, EAR, and HIPAA.

| ![](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhsKU9MCbl-U7ml3eu3acHWzZ6XHI0zo2qAVAfOU7vSr_mGZmi0NIHs6SQpKtPY80uqhHIih727QbaUeNarYD0xJGlCbJdZrX4SVLl6bFxrUIKw4ss7kqZBPndq7_B1Zswbsr9ZQz-JShfjeFTibPgwm2TL5dIf__0l-DPvYdt5mCYu1j9Etrkghe2caUE/s1600/Automatically%20apply%20client-side%20encryption%20(CSE)%20to%20confidential%20Editors%20and%20Drive%20files,%20now%20available%20in%20Beta%20-%207333.png>) | 
| End-user notification of admin led additional encryption. | 

**Key capabilities in beta:**

- **Comprehensive file and location support:** Policy-Based Enforcement automatically encrypts files matching rule conditions across both my Drive and [shared drives](https://knowledge.workspace.google.com/admin/drive/allow-users-to-create-shared-drives). Policy-Based Enforcement [scans all file types supported by Workspace Rules](https://knowledge.workspace.google.com/admin/security/about-dlp-for-drive#whats-scanned), including Google Docs, Sheets, and Slides, Microsoft Office files (.docx, .xlsx, .pptx), and additional non-native formats such as PDFs and images.
- **End-user transparency:** When users open a file encrypted by an administrative policy, they receive an in-product contextual notification informing them of the update.
- **Audit logging and proactive alerting:** Admins can monitor encryption activity and outcomes within the [security investigation tool (SIT)](https://knowledge.workspace.google.com/admin/security/about-the-security-investigation-tool) and will receive [alert center notifications](https://knowledge.workspace.google.com/admin/security/use-the-alert-center) if their external Key Access Control List Service (KACLS) is unreachable or experiencing issues.

### Getting started

- **Admins:**
- **Enrollment required:** This feature is available in beta to eligible customers. To request access, complete the [Policy-Based Enforcement beta Application](https://forms.gle/SK6NopRMK2nw2KaA6) with your domain information. Customers must have Assured Controls or Assured Controls Plus licenses to enable the feature.
- **Configuration:** This feature is OFF by default and can be configured in the Admin console. Once allowlisted, eligible domains will receive onboarding and configuration documentation.
- **End users:** There is no end-user setting for this feature. When opening a file that has been encrypted by a rule, users will see an informational banner indicating that additional encryption was applied by their administrator.

### Rollout pace

- [Rapid Release and Scheduled Release domains:](https://support.google.com/a/answer/172177) Available now for eligible customers enrolled in the Policy-Based Enforcement beta allowlist

### Availability

- Available to Google Workspace customers with the **Google Workspace Assured Controls** or **Assured Controls Plus** add-on to Enterprise Plus who have enrolled in the [Policy-Based Enforcement beta](https://forms.gle/SK6NopRMK2nw2KaA6).

### Resources

- Google Workspace Admin Help: [About client-side encryption](https://support.google.com/a/answer/10741897)
- Google Workspace Admin Help: [Apply client-side encryption using data protection rules (beta)](https://knowledge.workspace.google.com/admin/security/apply-client-side-encryption-using-data-protection-rules?utm_source=plink&utm_medium=redirect&utm_campaign=apply-cse-dlp)
- Google Docs Editors Help: [Get started with encrypted files in Drive, Docs, Sheets & Slides](https://support.google.com/docs/answer/10519333)
- Beta Program Registration: [Policy-Based Enforcement beta application](https://forms.gle/SK6NopRMK2nw2KaA6)
