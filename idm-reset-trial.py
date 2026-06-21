import os
import sys
import subprocess

os.system("taskkill /im IDMan.exe /f /t 2>nul")

if os.path.exists(r"C:\Windows\SysWOW64"):
    HKCR = r"HKCR\Wow6432Node\CLSID"
    HKLM = r"HKLM\SOFTWARE\Wow6432Node\Internet Download Manager"
else:
    HKCR = r"HKCR\CLSID"
    HKLM = r"HKLM\SOFTWARE\Internet Download Manager"

HKCU = r"HKCU\Software\DownloadManager"

clsid_list = [
    "{07999AC3-058B-40BF-984F-69EB1E554CA7}",
    "{5ED60779-4DE2-4E07-B862-974CA4FF2E9C}",
    "{6DDF00DB-1234-46EC-8356-27E7B2051192}",
    "{7B8E9164-324D-4A2E-A46D-0165FB2000EC}",
    "{D5B91409-A8CA-4973-9A0B-59F713D25671}"
]

for clsid in clsid_list:
    reg_path = f"{HKCR}\\{clsid}"
    os.system(f'reg delete "{reg_path}" /f 2>nul')

values = ["Email", "FName", "LName", "Serial"]
for val in values:
    os.system(f'reg delete "{HKCU}" /v {val} /f 2>nul')

for val in values + ["InstallStatus"]:
    os.system(f'reg delete "{HKLM}" /v {val} /f 2>nul')

print("Complete.")