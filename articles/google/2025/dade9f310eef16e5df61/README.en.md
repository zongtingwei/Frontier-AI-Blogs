# Google Drive launches limited-access folders and outlines permission inheritance changes

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-02-18

The blog announced general availability of limited-access folders in shared drives and My Drive, allowing content with different access scopes to coexist in one directory; users unable to open a folder could still see its name. It outlined plans to standardize access restrictions by 2026, phase out “Update item only,” and apply limited access to existing items shared less broadly than their parent folders, without immediately changing who could access them but preventing subsequent parent sharing changes from propagating to those items.

## Practical use

The announcement can support reviews of folder permission inheritance, organization of sensitive materials, and checks for Drive API applications that depend on previous access behavior.

## Evidence and limitations

These were release and migration plans at the time, not confirmation that implementation has since finished. Shared drive managers and My Drive folder owners always retain access to their respective limited-access folders; restricted access does not hide folder names. The post also planned mandatory adoption of the new API behavior in February 2026 and changes to “Editors can change permissions and share” by August 2025: disabling it would still block direct sharing, but parent permission changes could propagate; existing disabled items were to receive limited access, while items with the setting disabled after August 2025 would not receive it automatically.

[Source](https://workspaceupdates.googleblog.com/2025/02/updating-access-experience-in-google-drive.html)
