# Changing default scope for Service Settings delegated admins 

Source: https://workspaceupdates.googleblog.com/2020/02/security-center-delegated-admin-service-settings.html

### Quick launch summary

We’re changing the default scope for delegated admins with the
[“Service Settings” privilege](https://support.google.com/a/answer/1219251?#service_settings). As a result, some admins may need to be re-granted access to the security center.

Previously, when an admin was assigned the “Service Settings” privilege, the “Security Center” privilege was also checked by default. Now, the “Security Center” must be granted specifically. As a result of this change, some delegated admins may lose their security center privileges. If this happens to an admin that should have access to the

[security center](https://gsuite.google.com/products/admin/security-center/), a Super Admin of the domain can grant them (or the administrator role they are assigned) permission at Admin console > Admin roles.

### Getting started

- Admins: This feature will be ON by default. Use our Help Center to learn more [about administrator roles](https://support.google.com/a/answer/33325) or granting [security management privileges in G Suite](https://support.google.com/a/answer/1219251?#user_security).
- End users: No impact to end users.

### Rollout pace

- [Rapid Release domains](https://support.google.com/a/answer/172177): Full rollout (1–3 days for feature visibility) starting on Feb 3, 2020.
- [Scheduled Release domains](https://support.google.com/a/answer/172177): Full rollout (1–3 days for feature visibility) starting on Feb 3, 2020.

### Availability

- Available to all G Suite customers
