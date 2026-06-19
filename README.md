# ⚡ Akatsuki — Ethical Hacking & Penetration Testing Toolkit

```
 █████╗ ██╗  ██╗ █████╗ ████████╗███████╗██╗   ██╗██╗  ██╗██╗
██╔══██╗██║ ██╔╝██╔══██╗╚══██╔══╝██╔════╝██║   ██║██║ ██╔╝██║
███████║█████╔╝ ███████║   ██║   ███████╗██║   ██║█████╔╝ ██║
██╔══██║██╔═██╗ ██╔══██║   ██║   ╚════██║██║   ██║██╔═██╗ ██║
██║  ██║██║  ██╗██║  ██║   ██║   ███████║╚██████╔╝██║  ██╗██║
╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝   ╚═╝   ╚══════╝ ╚═════╝ ╚═╝  ╚═╝╚═╝
```

> **"With great power comes great responsibility."**

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=flat-square&logo=python)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)
[![Tools](https://img.shields.io/badge/Tools-100%2B-red?style=flat-square)](modules/tools_db.py)
[![Labs](https://img.shields.io/badge/Labs-8-orange?style=flat-square)](#labs)
[![Ethics](https://img.shields.io/badge/Use-Ethical%20Only-yellow?style=flat-square)](#legal-disclaimer)

---

## 📋 Overview

**Akatsuki** is a comprehensive, Python-based ethical hacking and penetration testing toolkit designed for **security researchers, students, and authorized professionals**. It combines 8 interactive security labs, a database of 100 real-world tools, and an ethical certification system — all protected by a secure access code.

**Access Code:** `2011`

---

## 🚀 Quick Start

```bash
# Clone the repository
git clone https://github.com/mohmmadsedeg30-design/Akatsuki.git
cd Akatsuki

# Install dependencies
pip install -r requirements.txt

# Launch Akatsuki
python3 akatsuki.py
```

**Enter access code:** `2011`

---

## 🔬 Labs

| # | Lab | Tools | Description |
|---|-----|-------|-------------|
| 1 | 🌐 **Network Security Lab** | 7 | Port scanner, banner grabber, ping sweep, DNS enum, traceroute, subnet calc |
| 2 | 🕸️ **Web Application Lab** | 6 | SQLi detector, XSS scanner, dir brute-forcer, SSL checker, CORS checker, header analyzer |
| 3 | 🔑 **Password Security Lab** | 5 | Strength checker, hash identifier, hash generator, dictionary cracker, password generator |
| 4 | 🔍 **OSINT Lab** | 6 | WHOIS, DNS enum, IP geolocation, subdomain enum, Google Dorks guide, email header analyzer |
| 5 | 📱 **Social Media Security Lab** | 4 | Account audit, attack vectors, 2FA guide, HaveIBeenPwned breach check |
| 6 | 🎣 **Phishing Awareness Lab** | 3 | URL quiz, URL analyzer, defense guide |
| 7 | 🔒 **Cryptography Lab** | 6 | Caesar cipher, Base64, XOR, ROT13, AES (Fernet), hash comparison |
| 8 | 🧪 **Digital Forensics Lab** | 4 | File metadata, hex dump, strings extractor, log analyzer |

---

## 📚 Tools Database

Browse and search **100 real-world ethical hacking tools** organized by category:

| Category | Tools |
|----------|-------|
| Network Scanning | Nmap, Masscan, Zmap, Angry IP Scanner, Netdiscover |
| Vulnerability Scanning | OpenVAS, Nessus, Nikto, Nuclei, Vuls |
| Web Application | Burp Suite, OWASP ZAP, SQLMap, WPScan, Gobuster, Ffuf, Wfuzz |
| Password Cracking | Hashcat, John the Ripper, Hydra, Medusa, RainbowCrack |
| Wireless Security | Aircrack-ng, Kismet, Wifite, Reaver |
| Exploitation | Metasploit, BeEF, RouterSploit, SearchSploit |
| OSINT | Maltego, theHarvester, Shodan, Recon-ng, SpiderFoot, Amass |
| Network Sniffing | Wireshark, tcpdump, Ettercap, Bettercap, MITMProxy |
| Digital Forensics | Autopsy, Volatility, Binwalk, ExifTool, Steghide |
| Social Engineering | SET, Gophish, King Phisher |
| Cryptography | OpenSSL, GPG, CyberChef, Cryptool |
| Reverse Engineering | Ghidra, IDA Pro, Radare2, x64dbg |
| Mobile Security | MobSF, Drozer, Frida, APKTool, jadx |
| Cloud Security | ScoutSuite, Prowler, Pacu, CloudMapper |
| IDS/IPS | Snort, Suricata, YARA |
| Malware Analysis | Cuckoo Sandbox, VirusTotal |
| Security OS | Kali Linux, Parrot OS, BlackArch |

---

## 🏗️ Project Structure

```
Akatsuki/
├── akatsuki.py              # Main entry point
├── requirements.txt         # Python dependencies
├── README.md
├── LICENSE
├── core/
│   ├── auth.py              # Access control (SHA-256 protected)
│   ├── banner.py            # ASCII banner & intro
│   ├── menu.py              # Main menu
│   ├── session.py           # Session tracking
│   └── certificate.py       # Ethical certificate issuer
├── labs/
│   ├── lab_network.py       # Network security lab
│   ├── lab_web.py           # Web application lab
│   ├── lab_password.py      # Password security lab
│   ├── lab_osint.py         # OSINT lab
│   ├── lab_social.py        # Social media security lab
│   ├── lab_phishing.py      # Phishing awareness lab
│   ├── lab_crypto.py        # Cryptography lab
│   └── lab_forensics.py     # Digital forensics lab
├── modules/
│   ├── tools_db.py          # 100 tools database
│   └── report.py            # Session report generator
├── reports/                 # Auto-generated session reports
└── certificates/            # Issued ethical certificates
```

---

## 🛡️ Features

- **🔐 Secure Access** — SHA-256 protected access code (`2011`)
- **📜 Ethical Certificate** — Personalized certificate issued after ethical pledge
- **📊 Session Reports** — JSON reports of all activities
- **🎨 Beautiful CLI** — Rich-powered colorful interface
- **🔧 Real Tools** — Actual network/web/OSINT operations (not simulations)
- **📚 100 Tools DB** — Searchable database of real security tools
- **🌐 English Interface** — Clean, professional English UI

---

## ⚙️ Requirements

- Python 3.8 or higher
- Linux / macOS / Windows (WSL recommended)
- Internet connection (for OSINT/web labs)

```
rich>=13.0.0
requests>=2.28.0
dnspython>=2.3.0
python-whois>=0.8.0
cryptography>=41.0.0
pyfiglet>=0.8.0
```

---

## 🎓 Learning Path

1. **Start with Phishing Awareness Lab** — Understand the most common attack vector
2. **Password Security Lab** — Learn why strong passwords matter
3. **OSINT Lab** — Practice passive reconnaissance
4. **Network Lab** — Active reconnaissance techniques
5. **Web Application Lab** — OWASP Top 10 vulnerabilities
6. **Social Media Lab** — Protect your digital identity
7. **Cryptography Lab** — Understand encryption
8. **Forensics Lab** — Investigate and analyze

---

## ⚖️ Legal Disclaimer

> **IMPORTANT:** This toolkit is designed exclusively for:
> - Authorized penetration testing on systems you own
> - Security education and research
> - CTF (Capture The Flag) competitions
> - Security awareness training
>
> **Unauthorized use against systems you do not own or have explicit written permission to test is ILLEGAL** under the Computer Fraud and Abuse Act (CFAA), the Computer Misuse Act, and equivalent laws worldwide.
>
> The authors assume NO liability for misuse of this tool.

---

## 📄 License

MIT License — See [LICENSE](LICENSE) for details.

---

## 🔴 Akatsuki Team

*"Pain leads to knowledge. Knowledge leads to power. Power must be used ethically."*
