# Updated Admin console for 2-Step Verification and SSO for SAML controls

Source: https://workspaceupdates.googleblog.com/2020/05/new-admin-controls-2-step-verification-SSO-SAML.html

### Quick launch summary

We’re making two updates to the Admin console:

**New 2-Step Verification (2SV) controls:**

We’re updating the controls you use to configure 2SV in the Admin console. You may notice:

- A new “2-Step Verification settings” section of the Security page where you can turn 2SV on or off and control other related settings. You can find this at *Admin console > Security > 2-Step Verification*.
- The ability to turn 2SV enrollment on or off for each organizational unit (OU). Previously you could only turn it on or off for the whole domain. Once it’s turned on, additional 2SV policies can be adjusted.
- New interfaces which prevent admins accidentally locking themselves out of an account by enforcing 2SV without being enrolled in 2SV.
- An updated and streamlined interface.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhKIPIFtmQGyzFhSh3jqThlG4k6-5weqz_BMOlnn3Q9hKgvGh06jdXlcHm5k3_K5jq83TsF3ydGUzy7d4hxHGOdHO4K28lE79Q0EwaCePInIsWb2mXZMvWycR51JLfPSPoWOFIt5JkVFco/s640/new+2sv+settings+in+the+admin+console.png)

*The new 2-Step Verification settings section in the Admin console*

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiqxlyMx3113Dz3YAbiMJ8JQiac1S39XDhiKSEEk_6oOITQta2v9cxOCsuqLmJfC4uB6DNnaIEiffaKyOFUJNK7AMnlvw5duF3lla_zyWr8j7k-MSOtRzfqVxJxaryedV-fcZ1Coy4A1_s/s640/2sv+settings+in+the+admin+console.png)

*In the 2SV section you can configure 2-Step Verification enforcement by OU*

**New section for single sign-on settings for SAML applications**

We’re making some updates to the settings you use to set up single sign-on for SAML applications. You may notice:

- The settings that apply to all SAML applications when Google is the Identity Provider (IdP) are now in their own section in Security settings at *Admin Console > Security > Set up single sign-on (SSO) for SAML applications*.
- The functionality is not changing but you will find a more streamlined experience for managing certificates and to download IdP metadata.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiSIx2UtrAI0QouTFiXbabEwyv5UNVn0SCbgLI1XKrpNK7b0dGEHrGlIrXbfHNmDXqwfBZwbYILt_PzoGgzQugqEkJ2NwEdbIXQ1DuS3CEc6kOkafPVSdqTkFG7mCtg4hVaiFiqBiYf9PU/s640/new+SSO+for+SAML+section.png)

*The new SSO for SAML settings section in the Admin console*


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgU6odxn6VZKybmxZR2KzasD-BMh3K70OJmowcCoJDiK7dmGSCVX3W763Xry5tuSuPGEaAnCzHMjpijZsz1N1D1vdEy2I6SXwpWcf1yhWG57hUWo_zLQI3kdObFajJH-02OkgpHD-qWr20/s640/SSO+for+SAML+settings.png)

*The new SSO for SAML area where you can control related settings*


### Getting started

- **Admins:** The new per-OU 2SV enrollment feature will be set to ON at the organization level (root OU) if and only if you had allowed 2SV enrollment for your organization prior to this launch, so that there is no change in behavior for your organization. After the launch, you can now change 2SV enrollment at an OU level. You can also use [exception groups](https://support.google.com/a/answer/2370108) for 2SV enrollment settings, similar to how 2SV enforcement settings support them. Visit the Help Center to learn more about [how to deploy 2-Step Verification for your organization](https://support.google.com/a/answer/9176657).
- **End users:** There is no end user impact for the feature.

### Rollout pace

- [Rapid and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on May 20, 2020

### Availability

- Available to all G Suite and Cloud Identity customers
