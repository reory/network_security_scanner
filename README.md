# Network Security Scanner 🛡️

![Last Commit](https://img.shields.io/github/last-commit/reory/network_security_scanner?cacheSeconds=60)
![Repo Size](https://img.shields.io/github/repo-size/reory/network_security_scanner?cacheSeconds=60)
![License](https://img.shields.io/badge/License-MIT-green)

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Kivy](https://img.shields.io/badge/Kivy-3776AB?style=for-the-badge&logo=kivy&logoColor=white)
![Scapy](https://img.shields.io/badge/Scapy-Packet_Crafting-blueviolet?style=for-the-badge&logo=scapy&logoColor=white)

A lightweight, cross-platform (Windows-focused) network auditing tool built with Python, KivyMD, and Scapy. This application performs ARP broadcasting to discover active devices on a local network and enriches the data with manufacturer information via MAC OUI lookup.

---

## 📚 Table of Contents

- [Why This Project Exists](#-why-this-project-exists)
- [Screenshot](#-screenshot)
- [Features](#-features)
- [Project Structure](#-project-structure)
- [How To Run](#️-how-to-run)
- [Installation](#installation)
- [Challenges Faced](#-challenges-faced--lessons-learned)
- [Roadmap Features](#️-roadmap-features)
- [Notes](#-notes)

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

- Real-time Network Discovery: Discover IP and MAC addresses within a specified CIDR range (e.g., /24).

- Manufacturer Identification: Automatically identifies device vendors (Apple, Samsung, etc.) using the MacVendors API.

- Multi-threaded Execution: Scans run in a background thread to keep the UI responsive and "jank-free."

- Modern UI: Clean Material Design interface with pagination and sorting.

- Production Logging: Integrated with Loguru for detailed, colour-coded terminal output and persistent log files.

---

## 📁 Project Structure
```
network_security_scanner/
├── venv/                   
├── main.py                 # Primary application logic and UI
├── screenshots             # Screenshots 
├── requirements.txt        # Project dependencies
├── .gitignore              # Files to exclude from Git
├── scanner_debug.log       # Auto-generated log file
└── README.md               
```

---

## 🛠️ How to Run

Prerequisites
Python 3.10+

- Npcap: Required for Scapy to send/receive raw packets on Windows.

- Administrator Privileges: You must run your terminal/IDE as Administrator to allow Scapy to access the network interface.

---

## Installation
Clone the repo:

```Bash
git clone https://github.com/reory/network-security-scanner.git
cd network-security-scanner
```

### 📋 Requirements

- Python 3.10+
- Windows 10 / 11
- Npcap
- Administrator privileges

### Create and activate virtual environment:

```Bash
python -m venv venv
.\venv\Scripts\activate
```

### Install dependencies:

```Bash
pip install -r requirements.txt
```

## Run the app:

```Bash
python main.py
```

---

# 🚧 Challenges Faced & Lessons Learned

- KivyMD Versioning: Navigating the transition between KivyMD 1.2.0 (Stable) and 2.0.0 (Dev). I opted for 1.2.0 to ensure MDDataTable stability.

- Windows Interface Routing: Overcame issues where Scapy would target disconnected adapters by implementing conf.route to auto-detect the active Gateway interface.

- UI Threading: Learned to use Kivy's Clock.schedule_once to safely update the UI from a background scanning thread, preventing application freezes.

---

# 🗺️ Roadmap Features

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

# 📝 Notes
- Permissions: If the app hangs on "Scanning," ensure you are running as Administrator.

- API Limits: **Important** The vendor lookup uses a free API which may rate-limit requests if scanning very large networks.

- Happy coding, reach out if you want to contribute.🐍

---

* **Built by Roy Peters** 😁
- Contact details
[![LinkedIn](https://img.shields.io/badge/LinkedIn-%230077B5.svg?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/roy-p-74980b382/)