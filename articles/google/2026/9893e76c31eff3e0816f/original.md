# Introducing guest accounts: Collaborate securely and communicate with non-Workspace users in Google Chat

Source: https://workspaceupdates.googleblog.com/2026/03/introducing-guest-accounts.html

**Update (November 17, 2026):**We have updated this post to reflect that the API capability to create guest accounts is now generally available (GA). It was previously available in Beta.

Today, we're excited to announce the general availability of **guest accounts** in Google Workspace. Guest accounts empower organizations to securely collaborate with customers, partners, and vendors that are not on Google Workspace. More than secure, real-time messaging in Google Chat, guest accounts enable organizations to extend their security and data protection policies to these non-Workspace users. Whether it’s collaborating on a marketing brief in Google Docs or a presentation in Google Slides, non-Workspace users with guest accounts adhere to your organization’s security policies.

**How it works**


When an end user in your organization invites an external, non-Workspace user in Google Chat through a direct message (DM) or Chat Space, a guest account is provisioned for that external user within your Workspace domain with a unique account identifier. These guest accounts are also automatically placed in a dedicated "Workspace Guests" Organizational Unit (OU) in the Admin console, with [default security policies](https://knowledge.workspace.google.com/admin/users/advanced/update-workspace-guest-ou-settings) designed for these external users.

When communicating with guest accounts in DMs or Chat Spaces, your organization’s end users will see a teal “external” label for guest accounts. This is similar to the yellow “external” label that we have utilized in Google Chat to indicate external Workspace users. Guests can be @mentioned across supported Workspace app surfaces, similar to any other user. This means that end users can invite guests via Chat and collaborate with them using Chat, Drive, Docs, Slides, Sheets, and Meet.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjyK5k25fKeHoNkrUUVcWk-ZMSTfchRDcd8vSKj9D8jpBiJlH1ywYHV6Vxmi2dZu0U1Rgu_UpqDgo7nhwDFn09E4wUMgWH3MSLV8B_omgxK5ViCxqFErfamyVOLe7ZRsdLllIT-z22daklqBD69VtL76HlyxZGADbo6uM-DW2xsPekrHqfSmUCOelvamK0/s16000/Introducing%20guest%20accounts%20Collaborate%20securely%20and%20communicate%20with%20non-Workspace%20users%20in%20Google%20Chat%206217-Updated.gif)

**Granular admin settings**

Workspace admins have full visibility and control. The guest accounts capability is tied to your existing [external chat settings](https://knowledge.workspace.google.com/admin/chat/control-external-chat-and-spaces-chat-options). If you have external chatting enabled, end users in your organization can now start inviting non-Workspace users in Chat to collaborate with you.

- **Manage guest access settings:** Manage who can invite guests to your organization.
- **Manage guest lifecycle:** View and manage all provisioned guest accounts in the admin console and through APIs.
- **Policy enforcement:** Guest accounts have a few [default security settings](https://knowledge.workspace.google.com/admin/users/advanced/update-workspace-guest-ou-settings) that are not inherited from the Root OU. This  helps organizations get started from a baseline security posture for guest accounts. View the defaults and apply your org specific policies to the "Workspace Guests" OU, such as [2-step verification](https://knowledge.workspace.google.com/admin/security/deploy-2-step-verification) or [context-aware access](https://knowledge.workspace.google.com/admin/security/about-context-aware-access).

Your organization retains full ownership of data created and shared within your Workspace domain when collaborating with users using guest accounts. Moreover, external users with guest accounts cannot create or own new files in Google Drive; they can only be invited to collaborate on existing files.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgF9-u8nQfo7DYVVsRQquBC74S4-rv72qHy3JtKhq8-G0-4sRAF6t7L6yfXU2gYbZjiUao4CvNHdXIytRDEz36L9nqHJ-uL7AdVHkWObUC-zZ37KZ9LBZFJpirQAZOPUHcA6pIqzNEkdpsz-4EG7bkyYV5rFpR0DSTcjNWLK2UkkxHakAdolb2ULdeBZpM/s16000/Introducing%20guest%20accounts%206217-2.png)

To learn more about the full set of capabilities for guest accounts and features available to host organization’s administrators to manage these guest accounts, take a look at the [detailed documentation](https://knowledge.workspace.google.com/p/manage-workspace-guests).

**Important notes**


- Guest accounts are created only for non-Workspace external users. Functionality to collaborate with external Workspace users and consumer Google accounts remains unchanged and does not require guest account creation. API capability to create guests is also available.
- If you use trusted domains to only allow sharing only with certain organizations outside of your business, you can now start adding non-Workspace domains to your [allowlisted domains](https://knowledge.workspace.google.com/admin/domains/allow-external-sharing-with-only-trusted-domains) to start collaborating securely with non-Workspace domains. Note that setting up trusted domains prevents your organisation from collaborating with consumer Google accounts. This includes collaboration with non-Workspace users who may have created consumer Google accounts using their work email address.
- Guests are modelled as a type of user. In the [Directory API](https://developers.google.com/workspace/admin/directory/v1/guides), user.list will now include guests by default. The API now also includes a new field is\_guest\_user to identify guests. Guests will not be auto provisioned to existing 3P SAML apps that support automated user provisioning.

### Getting started

- **Admins:**
- [External chat settings](https://knowledge.workspace.google.com/admin/chat/control-external-chat-and-spaces-chat-options): At launch, end users who can chat externally will be able to invite and collaborate with non-Workspace external users in Chat by default. You can control which users are allowed to chat externally using the existing external chat settings.
- [Guest invitation setting](https://knowledge.workspace.google.com/admin/users/advanced/manage-workspace-guests#turn-guests-on-off): You can restrict who can invite guest accounts in your organization using the guest invitation setting. This defaults to ON for everyone who can chat externally in your organization.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgpixIpKlve811Gl1iRcspEqo6drCeRn4ulapBMDDiYNQc6euTfuk51jIbgfLbrQFieJfPJNTJxI4fY3BTITMuCjcQ7_j_VozlGmIu6DxwGz7oG8dcVgH_ytg43WtGtJvqxBOOcNr9vyZuYx0wiyNj5SpReIlXe0GnkYW0iXqe10_MPv40Xq_V4SpnZsPs/s16000/Introducing%20guest%20accounts%206217-33.png)

- **End users:** End users who can collaborate externally and have been permitted by admins to invite end users will be able to invite and collaborate with non-Workspace external users in Chat using guest accounts.

- **Guests:** Non-Workspace external users will receive an email invitation to their primary email address when invited by the host organization. Guests can sign up to start collaborating. Guests have limited feature capabilities available, similar to Workspace external users.

### Rollout pace

- **Admin controls**
- [Rapid Release and Scheduled Release domains:](https://support.google.com/a/answer/172177) Gradual rollout starting on March 26, 2026, and completing on April 10, 2026. Admins will be notified in Chat when the settings are available in their organization.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgOo4D5zbQw2otUzpC_XHiESR1FR2-J7XmMmaBy1gaw0ABo1uIo17i-WszAkExykr8X8NlOWR-XqDJrNpEcUXV7lqk0R_yy_VyREeA5iyH7wJBgoXk_uo03cqJvHqM9oczZaBvoMIBiJf1A3AB2Hq2123dG8QvUBdt7zTwoNCfox9Dn_oX2ThbhVZIGqDQ/s16000/Introducing%20guest%20accounts%206217-4.png)

- **End user capabilities**
- [Rapid Release domains:](https://support.google.com/a/answer/172177) Full rollout starting April 14, 2026, and completing on April 20, 2026
- [Scheduled Release domains:](https://support.google.com/a/answer/172177) Full rollouts starting on April 27, 2026, and completing on May 8, 2026

### Availability

- **Business:** Business Starter, Standard, and Plus
- **Enterprise:** Enterprise Starter, Standard, and Plus

### Resources

- Google Workspace Admin Help: [Manage Workspace guests](https://knowledge.workspace.google.com/admin/users/advanced/manage-workspace-guests)
- Google Workspace Admin Help: [Chatting with external users](https://support.google.com/a/answer/9296706)
- Google Chat Help: [Invite external guests in Google Chat](https://support.google.com/chat?p=guestpass)
- Google Chat Help: [Create a guest account in Google Chat](https://support.google.com/chat?p=guestpass_guests)
