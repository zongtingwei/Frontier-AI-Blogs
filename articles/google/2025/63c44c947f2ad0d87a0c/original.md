# Fine-tune your network for Meet live streaming with extended quality metrics

Source: https://workspaceupdates.googleblog.com/2025/11/fine-tune-network-meet-live-streaming-metrics.html

### What’s changing

Meet audit events logged for live stream viewers now contain an extended set of quality metrics. These metrics can help admins understand their viewers' perceived quality when participating in live streams. The quality metrics can be used to identify potential network configuration adjustments that can improve the live streaming experience.

The audit events contain quality metrics about both direct media delivery from Google's servers and peer-assisted media delivery when eCDN is used.

| ![Some examples of the new quality metric fields](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjq4wn0u8KnM9elQG9glv96Jdk1ZdgfBKJZrMBeVinMU2HhwKaR8Qu8Im_aiPg0FpdZ44Z5rU_GnxuPwR_VBTvtfY5jEmBYBaghqi9ss7NrLTLDhXNxR48DzDxZJNrGQGd8Lb3D67-0xDkNB4FNZSRWkyt5uLYYLBGyvhAak8K2PIUFiuYZ-3zRY9N7kDbF/w640-h390/Some%20examples%20of%20the%20new%20quality%20metric%20fields.png) | 
| Some examples of the new quality metric fields | 

### Getting started

- **Admins:** Access audit events for Meet through the [Admin SDK](https://developers.google.com/workspace/admin/reports/v1/appendix/activity/meet#livestream_watched).

### Rollout pace

- Available now

### Availability

Audit events are logged for live stream viewers of all Google Workspace customers. Hosting live streams is available to organizers with an eligible Workspace license, including:

- Enterprise Standard and Plus
- Enterprise Essentials Plus
- Education Plus and Teaching and Learning add-on
