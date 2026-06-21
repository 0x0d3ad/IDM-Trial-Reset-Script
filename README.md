# IDM Trial Reset

> ⚠️ **EDUCATIONAL PURPOSES ONLY** - This script resets IDM trial period by removing license registry entries.

---

## Quick Start

```bash
python idm-reset-trial.py
```

---

## What It Does

| Action | Description |
|--------|-------------|
| **Kill IDM** | Terminates IDMan.exe process |
| **Detect OS** | Auto-detects 32/64-bit Windows |
| **Remove CLSID** | Deletes 5 browser integration registry keys |
| **Clear License** | Removes Email, FName, LName, Serial from HKCU & HKLM |
| **Reset Status** | Deletes InstallStatus registry value |

---

## Registry Changes

### Deleted Keys
```
HKCU\Software\DownloadManager\Email, FName, LName, Serial
HKLM\SOFTWARE\...\Internet Download Manager\Email, FName, LName, Serial, InstallStatus
HKCR\...\CLSID\{5 GUIDs}
```

---

## Requirements

- Windows 7/8/10/11
- Python 3.6+

---
