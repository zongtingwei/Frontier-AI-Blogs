# Adding new admin settings to control Google Form responses 

Source: https://workspaceupdates.googleblog.com/2025/06/new-admin-settings-to-control-google-forms-responses.html

### What’s changing

Following [last year's announcement](https://workspaceupdates.googleblog.com/2024/12/add-granular-control-to-google-forms.html) of form creators being able to limit Google Form response access to specific users, groups, or target audiences, we’re introducing granular admin controls for form responses.

Specifically, admins can now independently control two distinct settings:

- Whether users in their domain can respond to forms created externally.
- Whether users in their domain can share forms with external recipients.

This new setting may help minimize data exfiltration risks by enabling admins to implement specific security measures for Forms, independent of existing Google Drive sharing restrictions.

### Getting started

- **Admins:**
- The Forms specific admin override will be ON by default for external sharing of forms created in the domain and for responding to forms created externally.
- There are two distinct override settings to control if forms created inside a domain can be shared externally for responses and whether users inside the domain can respond to external forms. These overrides can be applied to [organizational units](https://workspaceupdates.googleblog.com/2015/03/set-google-drive-sharing-settings-by.html), similar to other Drive sharing policies.
- To control whether form owners can get responses from users outside their domain, *go to the Admin console > Drive and Docs settings > “Form responses > “Allow forms owned by users in \[your organization\] to accept responses from anyone with the link outside \[your organization\], even if external sharing isn't allowed.”*
- If turned ON, form owners can get responses either by [adding those users/groups as responders on a Form](https://support.google.com/docs/answer/2839588?hl=en) or by [allowing anyone with the link to respond to the form](https://support.google.com/a/users/answer/9303071#forms_control_access) even if Drive sharing to anyone with link is restricted by the admin.
- If OFF, the admin setting to control external sharing for Drive items will also apply to form responders. In this scenario, form owners could be restricted from sharing forms externally to users outside of the domain.
- To control whether users in the domain are permitted to respond to forms created outside of the domain, g*o to the Admin console > Drive and Docs settings > “Form responses” > “Allow users in \[your organization\] to submit responses to forms from users or shared drives. outside of \[your organization\], even if receiving external files isn't allowed.”*
- If ON, users in the domain will continue to be able to respond to external forms.
- If OFF, the admin setting to control whether external Drive documents can be shared into the domain will apply to Forms and form responders in your domain could be blocked from responding to external forms
- Visit the Help Center to learn more about [managing external sharing for your organization](https://support.google.com/a/answer/60781?hl=en).
- **End users:** There is no end user setting for this feature.

![new admin settings to control Google Form responses](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjaboqgb28oWkXLBo83oESFUpg0IVB06KYfGEXujnv7sC3hF5yVdJTvBxqhBbEnaDdV-ISCEGk5Y4scxdCw1LfBTr2K9Dt88M6yVAYOKmx0MgVTfBLyNHK2-BK5IJKk8Ap9jeg843Lo7OOAuqmKIOvxvh2nDY1GQ7h7v-hRsdwthd-zNhewio3eIRrKwqE/s16000/pDvJzcTF2zRVrRe.png)

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on June 17, 2025

### Availability

- Available to all Google Workspace customers
