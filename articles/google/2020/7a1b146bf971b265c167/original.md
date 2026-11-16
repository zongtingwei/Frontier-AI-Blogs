# Use group-based controls for LDAP client access permissions

Source: https://workspaceupdates.googleblog.com/2020/06/use-group-controls-for-ldap-clients.html

### Quick launch summary

You can now configure the access permissions for an
[LDAP client](https://support.google.com/a/topic/9173976)by group. Previously, controls were only available at the organizational unit (OU) level.

LDAP clients are in the

[secure LDAP service](https://gsuiteupdates.googleblog.com/2018/11/secure-ldap-now-available-simplify-login.html), which enables users to access traditional LDAP-based apps and IT infrastructure using their G Suite credentials. This new feature allows you to allow or prevent specific groups of users from signing in to an application. This can help you make sure only appropriate users are able to access and use specific applications.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjf2tTuC_pgkTrgNW8oPknr3QTSAnu9IJxKDAcrPIFIwsFGa8-J-reHZUk-l6Hf4H-Ki57vlSwxpN88FFzi9epHncd-gWsALf8Z3zRKxDu61p62MBmUl0qKQgTbVCE8Sj78GcYKkDqnSyQ/s640/group+based+control+LDAp+clients.png)

*Group-based controls for LDAP clients in the Admin console*

### Getting started

- **Admins:** You can add group-based controls to LDAP clients you have already configured, as well as any new clients you set up. Use our Help Center to learn more about how to [add and connect new LDAP clients](https://support.google.com/a/topic/9173976) and [configure access permissions for LDAP clients](https://support.google.com/a/answer/9058751).
- **End users:** No end user impact.

### Rollout pace

- [Rapid and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on June 9, 2020

### Availability

- G Suite Enterprise, G Suite for Education, G Suite Enterprise for Education, and Cloud Identity Premium customers
- Not available to G Suite Basic, G Suite Business, G Suite for Nonprofits, and Cloud Identity Free customers
