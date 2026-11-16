# Additional iOS data exfiltration enhancement: account level data sharing between Google Workspace apps and non-Google Workspace apps on or off 

Source: https://workspaceupdates.googleblog.com/2024/09/additional-ios-data-exfiltration-enhancements.html

### What’s changing

Admins can now enable content sharing on personal Workspace accounts while preventing data sharing from corporate Workspace accounts on iOS devices.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjqngOo8FA7w-Y5Q-8vhOLpM97V37M4HUW_TBJwaq2iELwMU8T2VUEcf9bsJklJnGL64W3OqgOuyABz_saMkOTDDcAhFfXIGlaHYst4PPqocY59cC4zBNW2hjh5n47cNNOPjd0xoNnD-MXFID4pgyzvEAz55PjZF8QDllLhW6hI5UayzQQKEyzCSbu_-Mg/s16000/dxp1.png)

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiIS2zNkSf4DemhkSxOIFbQFmH-ZCOHUnTv2XwfbOF8mtJ5w_7Fml30KhVzTRCrrc2QAGL4s2VPAv4ete1Em1BhV7uMdZoH3eDBYVs_AjdCoM_jod7GMSaWQZ32UJndIsCk0bJnTJInJDXuEf34yRD4KqpqGwIrkXbbtEEMN5Mplt4uw8h08FZkxEOdYyo/s16000/dxp2.png)

Additionally, admins can now prevent data sharing from unknown sources (typically non-Google Workspace apps) to personal Workspace accounts on Gmail, Drive, Docs, Sheets, Chat, and more, by setting a [managed configuration](https://support.google.com/a/answer/6328701#ios_managed_configurations).

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjiRY2fU3Ly25T9xbjpuR1ycwIR_IkqG2aOc7xVZk5ps1Vs2ZOeJioAf_KM156axMecyyeJmRUq1mweYTiFgGgE3VRsZHkB-1crvK5x7HMFiKM6w1Ii8e4XIg9WbOKAlCcwJnKZJ7DvMLPmlZTiHfx4c0IVTIGmi6VhPijOc05dk3Lx9-hhrGjUdJYWf7A/s16000/dxp3.png)

*The {customer\_id} is a unique customer ID that’s assigned to your account. You can find it in your Admin console at Account > Account settings > Profile.*

## Getting started

- **Admins:** Blocking sending of work data to personal apps, including all non-Google Workspace apps on the iOS share sheet, will be OFF by default and can be enabled at the OU level. These settings can be configured in the Admin console under *Devices > Mobile and endpoints > iOS settings > Data Sharing*. Visit the Help Center to learn more about [data protection on iOS devices](https://support.google.com/a/answer/6328700). Use this article in our Help Center to learn more about how to [set up the managed configuration, go to set up iOS apps with managed configurations](https://support.google.com/a/answer/6328701#ios_managed_configurations).
- **End users:** Sharing of data between Google Workspace apps and non-Google Workspace apps depends on your admin configuration. If you’re unable to share data between apps, you may see a warning message. Visit the Help Center to learn more about [how your iOS device is managed](https://support.google.com/a/users/answer/6098065).

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhVrtVOci9UU0_uUk-nob63aeZRC6zlfx-7WiRxziMvuZZn-GjKWgB_ugl0FZjdF0DHsYY7hmoXJY2YfgMpfs_1ZbTjLFg7TTSWdMYRq7JrHvuzHcqkGSUnBUPYPYGxAskZ590egYRGVzD5Gzz9gMMDaxB4CVEJEmE2HwQfsXzqoQ8nZ7J0RL9J3-J82AE/w296-h640/dxp4.png)

### Rollout pace

- [Rapid Release and Scheduled Release domains:](https://support.google.com/a/answer/172177) Full rollout (1–3 days for feature visibility) starting on September 19, 2024

### Availability

Available for Google Workspace:

- **Enterprise** Standard and Plus
- **Education** Standard and Plus
- **Enterprise** Essentials Plus
- **Frontline** Standard
- **Cloud Identity** Premium
