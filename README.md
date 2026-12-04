# 🛡️ Network Security Scanner

![Last Commit](https://img.shields.io/github/last-commit/reory/network_security_scanner?cacheSeconds=60)
![Repo Size](https://img.shields.io/github/repo-size/reory/network_security_scanner?cacheSeconds=60)
![License](https://img.shields.io/badge/License-MIT-green)

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Kivy](https://img.shields.io/badge/Kivy-3776AB?style=for-the-badge&logo=kivy&logoColor=white)
![Scapy](https://img.shields.io/badge/Scapy-Packet_Crafting-blueviolet?style=for-the-badge&logo=scapy&logoColor=white)

A lightweight network discovery tool built with Python, KivyMD, and Scapy.

The application performs ARP-based network scanning to identify active devices on a local network and enriches the results with manufacturer information using MAC OUI lookups.

---

## 📚 Table of Contents

- [Why This Project Exists](#-why-this-project-exists)
- [Screenshots](#-screenshots)
- [Features](#-features)
- [Project Structure](#-project-structure)
- [Installation](#-installation)
- [Launch Application](#-launch-application)
- [Challenges Faced](#-challenges-faced--lessons-learned)
- [Notes](#-notes)
- [Disclaimer](#️-disclaimer)
- [Roadmap Features](#️-roadmap-features)

---

## 🎯 Why This Project Exists

This project was created to explore low-level network discovery using `Scapy` while building a modern desktop interface with `KivyMD`. The goal was to provide a lightweight network auditing tool that can quickly identify active devices and their manufacturers on a local network.

---

## 📸 Screenshots

- Target network range input.
- One-click ARP network discovery.
- Real-time device enumeration.
- IP and MAC address identification.
- Manufacturer detection via OUI lookups.
- Online status visibility.

![User Interface](screenshots/scanner.png)

---

## 🚀 Features

- ARP-based device discovery
- IP and MAC address identification
- Vendor detection through MAC OUI lookups
- Background scanning to keep the UI responsive
- Sortable and paginated results table
- Structured logging with Loguru
- Windows-focused network auditing workflow

---

## 📁 Project Structure

```
network_security_scanner/
├── venv/                   
├── main.py                 # Primary application logic and UI
├── screenshots             # Screenshots 
├── pyproject.toml          # Project dependencies
├── uv.lock                 # uv dependencies
├── .gitignore              # Files to exclude from Git
├── scanner_debug.log       # Auto-generated log file
└── README.md               
```

---

## 📦 Installation

### 📋 Requirements

Prerequisites
- Python 3.10+
- Windows 10 / 11
- Npcap
- Administrator privileges
- Npcap: Required for Scapy to send/receive raw packets on Windows.

### Clone the repository

```Bash
git clone https://github.com/reory/network_security_scanner.git
cd network-security-scanner
```

### Create a Virtual Environment

```Bash
uv venv .venv
```

### Activate the Environment

```bash
# Windows
.venv\Scripts\activate

# Linux/MacOS
source .venv/bin/activate
```

### Install dependencies:

```Bash
uv sync
```

---

## 🚀 Launch Application

Launch the scanner

```Bash
uv run python main.py
```

> **Note:** On Windows, run the terminal as Administrator to allow Scapy access to the network interface.

---

# 🚧 Challenges Faced & Lessons Learned

- KivyMD Versioning: Navigating the transition between KivyMD 1.2.0 (Stable) and 2.0.0 (Dev). I opted for 1.2.0 to ensure MDDataTable stability.

- Windows Interface Routing: Overcame issues where Scapy would target disconnected adapters by implementing conf.route to auto-detect the active Gateway interface.

- UI Threading: Learned to use Kivy's Clock.schedule_once to safely update the UI from a background scanning thread, preventing application freezes.

---

# 📝 Notes
- Permissions: If the app hangs on "Scanning," ensure you are running as Administrator.

- API Limits: **Important** The vendor lookup uses a free API which may rate-limit requests if scanning very large networks.

- Happy coding, reach out if you want to contribute.🐍

---

## ⚠️ Disclaimer 

This tool is intended for educational, testing, and network auditing purposes on networks you own or are authorised to assess. Always obtain permission before scanning devices or networks that do not belong to you.

---

## 🗺️ Roadmap Features

- [ ] Custom Light/Dark Mode toggle
- [ ] Export scans to CSV
- [ ] Export scans to PDF reports
- [ ] Local OUI vendor database
- [ ] Device history tracking
- [ ] Port scanning module
- [ ] Scheduled network scans
- [ ] Hostname resolution
- [ ] Scan comparison reports

---

* **Built by Roy Peters** 😁
[![LinkedIn](https://img.shields.io/badge/LinkedIn-%230077B5.svg?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/roy-p-74980b382/)