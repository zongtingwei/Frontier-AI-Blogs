# Ransomware detection and file restoration for Google Drive available in beta

Source: https://workspaceupdates.googleblog.com/2025/09/ransomware-detection-file-restoration-google-drive.html

### What’s changing

We’re adding two new features to help organizations minimize the impact of ransomware attacks on personal computers. Specifically, we are adding these features in beta:

- **Ransomware detection:** When users have Google Drive for desktop installed on their computers, file syncing will be paused when ransomware is detected. The user will see a notification appear on their computer. Admins will see an alert in the Admin console security center. And notification emails will be delivered to both users and admins.
- **File restoration:** Users are able to restore their files to a previous version in Drive with ease, saving them time and money without paying a ransom. Users can select and restore multiple files prior to when ransomware infected their computer, making their files inaccessible.

### Getting started

**Admins:**


- Ransomware detection will be on by default for users in your organization. You can turn it on or off at the OU level by going to *Admin console > Apps > Google Workspace > Settings for Drive and Docs > Malware and Ransomware*. If ransomware is detected for your users, admins will receive an email and get an alert in the Alert center.
- Drive file restoration will be on by default. You can turn it on or off at *Admin console > Apps > Google Workspace > Settings for Drive and Docs > Drive file restoration*.
- Install the latest version of Drive for desktop on user computers (v.114 or later) to enable the detection alerts (syncing will still be paused on older versions).
- Visit the Help Center to learn more about [managing ransomware detection and file restoration for your organization](https://support.google.com/a/answer/16434595).

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjnx_PmKfPZwiZxlWXNR4aaCd_Dhr2FuH7RAZkT5yA6_bdY68H5fNmSHnj8Rr_qFN09SdrS7FLJaocJZZIAW132k7WHqfEbh7Q7Q4sjla-qOYl7rnj5cHdnjNEzmHy1QPtTr9f1G2diGYWYJhS1vfSSRXqP7IxCTe7NZrWAlWh0TZQoHL5F1_0k_jAyMoQ/w640-h508/Admin%20console%20setting%20for%20ransomware%20detection.png)

*The Admin console setting for ransomware detection* 

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhaHqEXZ7bwOgr4iKH7jvzMEA7heX1qKoG82f8HjPIu7BqO2SpBlUG07cOOv70twnuZLzAhsn0wpPUJqP1gTDCZahOuoJP2KqihnUny7a54xlX2rkH4MQgpuJVJf7p1_w7jGAerXbw-QCrQd-Sed9ypQJbeJbJWXwP-4xrGOW0vFmo3dzFZH-s_tDWKxEc/w640-h450/Admin%20console%20setting%20for%20file%20restoration.png)

*The Admin console setting for Drive file restoration*

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgor3_D8rV4lkeBmk11iFp4m5k2UiNnSja2EMG7pTGmGfgMjdpuOcH0VmT79h5EO6yqCtoOZ71Pu2I-951VDMQidHOpFxxsn-otrOYOEzD9wtvOGUMgkWWBFxo5IfGcebWvaFODnEDr-QxLZYnSD1sIxw7aGPtUKUMNBMtwHBzfb5IAJTfiR3v7vDdE_gQ/w640-h370/Admin%20email%20ransomware%20detected.png)

*Email to admins when potential ransomware is detected*

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjX7cCJBbNNCYL-Rfy3Ce96xPaLQX7-EBbIKh5KOIl4_v9SjgMN_tReGBOSUb2Cohf2eVp8GdFblmjoyjJzX-oRMu-xjvW2kO81md8tOBPUiLzy5_0MXd3dfIvPSCEykzS1VDZD20ZqnXkeeaBZMBlYFiUHF4fehIJua8zWZuHlW5M_-1-I9wDnaAN3k74/w640-h404/alert%20center%20ransomware%20detected.png)

*Admin alert in the Alert center with information on the potential ransomware detection*

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgts00V_fvNZsdFVvB5YNqi7k4uBs3veMTv_HTwo6naKJ9iLy5BuboPtS17kUeCzZp_zOXHGYdr1S41VAkbCfua8vmPTQ94PPNzCo1hb7Tm_Jwxm-kZoG8KfqgdaUwlCKDA3Uy4JCb8ntdX_ER-GBRAvDjxjOFW591ugeV6TW44cfObzlsRky2PIeZU-EI/w640-h572/alert%20detail%20ransomware%20detected.png)

*Alert detail on the ransomware detection*

**End users:**


- The availability of this feature will depend on your admin’s settings. If turned on and ransomware is detected, you will see the alerts and access the interface below.
- Use the Help Center to learn more about [restoring files in bulk with Google Drive](http://support.google.com/drive?p=drive_rewind_rollback).

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgjKzXW3w3kVeCUQNyO8qQVOnDoCyyQmOdfxTC9u2xOE6sujFQakXqES_uoOO8pTqAvOTsRO5OMtqZEW0l-5Y6g_7NN75xEuZFAOqamEi1_Cos-oHqceg9MFueR24qc6FHCkxp9iUVEMpW3dt1ox0sevwMuQiNvetWHyJ_mmgY3kMWCLJpVK9vgUBZD15w/w640-h444/end%20user%20ransomware%20alert.png)

*End user alert in Drive for desktop when ransomware is detected*

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhm1PiUGeS_LnsR5Oj_7LZYFeRV26dKqtgccbRCiFzmMGNTnQ0nJ4qdh5uXwcTguVw1StRWDFKwgBlZ6e585W2-gzQCB86qZXHyCLxSxUwo61idE1A5KNXEWFVKU21eY0R8ZGG7Dxm1IJ_jBCtdbXV6rZKUpcXdUAe2_bc-aDDn0fa34-UW8gRjlFNPMas/w640-h450/interface%20for%20file%20recovery.png)

*Interface to assist with file recovery*

### Rollout pace

**Admin console setting**

- [Rapid and Scheduled Release domains](https://support.google.com/a/answer/172177): Full rollout (1–3 days for feature visibility) starting on September 30, 2025.

**File detection and restoration features**

- [Rapid and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on October 14, 2025.

### Availability

**File restoration**

- Available to all Google Workspace customers, Workspace Individual Subscribers, and users with personal Google accounts

**Ransomware detection**

Available for Google Workspace:

- Business Standard, Plus
- Enterprise Starter, Standard, Plus
- Education Standard and Plus
- Frontline Standard and Plus

### Resources

- [Google Workspace Admin Help: Detect ransomware and recover files in Drive for desktop](https://support.google.com/a/answer/16434595) 
- [Google Help: Restore files in bulk with Google Drive](http://support.google.com/drive?p=drive_rewind_rollback)
- [Workspace blog: Block ransomware proliferation and easily restore files with AI in Google Drive](https://workspace.google.com/blog/product-announcements/ai-ransomware-detection-in-google-drive)
