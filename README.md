<p align="center">
<img width="350" alt="discord x fl studio" src="https://github.com/user-attachments/assets/34d0b798-5312-43b9-a5ba-ced4386b3db6" />
</p>

<div align="center">
  
# FL Studio Discord RPC
  
A lightweight, portable, and Open Source Discord Rich Presence for FL Studio.

<p>
    <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
    <img src="https://img.shields.io/badge/Discord-5865F2?style=for-the-badge&logo=discord&logoColor=white" alt="Discord">
    <img src="https://img.shields.io/badge/FL_Studio-FF0000?style=for-the-badge&logo=flstudio&logoColor=white" alt="FL Studio">
    <img src="https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge" alt="License">
    <img src="https://img.shields.io/badge/Windows-0078D6?style=for-the-badge&logo=windows&logoColor=white" alt="Windows">
  </p>

</div>


## Key Features

* **Portable & Lightweight:** No setup required. Drag & drop into your FL Studio folder (~10 MB RAM).
* **On-Demand:** Runs only when FL Studio is open and terminates instantly when you close it.
* **100% Transparent:** Open source Python code with zero residual background processes.
* **Works with any version of FL Studio**

---



<img width="450" alt="fl studio rpc" src="https://github.com/user-attachments/assets/05d46f15-d823-4cab-985b-17ef14a901ef" />


---

## Install

1. Download the latest `.zip` from **[Releases](../../releases)**.
2. Extract all contents into your FL Studio root directory:
   `C:\Program Files\Image-Line\FL Studio 21` (or your custom path).
3. Run **`FL_Launcher.exe`**.

> I highly recommend to create a shortcut for `FL_Launcher.exe` on your desktop or taskbar to open FL Studio with RPC.

---

## 🛠️ Building from Source

```bash
# Install dependencies
pip install pypresence psutil pygetwindow pyinstaller pillow

# Build RPC Client
pyinstaller --onefile --noconsole --icon=flscript_logo.ico fl_rpc.py

# Build Launcher
pyinstaller --onefile --noconsole --icon=fl_logo.ico FL_Launcher.py
