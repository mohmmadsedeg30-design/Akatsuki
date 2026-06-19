#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Akatsuki — 100 Ethical Hacking Tools Database
"""

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt
from rich import box

console = Console()

TOOLS_DATABASE = [
    # ── NETWORK SCANNING ──────────────────────────────────────────────────────
    {"id":  1, "name": "Nmap",           "cat": "Network Scanning",     "os": "All",     "url": "nmap.org",
     "desc": "The gold standard network scanner. Port scanning, OS detection, service version detection, NSE scripts."},
    {"id":  2, "name": "Masscan",        "cat": "Network Scanning",     "os": "Linux",   "url": "github.com/robertdavidgraham/masscan",
     "desc": "Fastest Internet port scanner. Can scan the entire Internet in under 6 minutes."},
    {"id":  3, "name": "Zmap",           "cat": "Network Scanning",     "os": "Linux",   "url": "zmap.io",
     "desc": "Single-packet network scanner capable of scanning the entire IPv4 address space."},
    {"id":  4, "name": "Angry IP Scanner","cat": "Network Scanning",    "os": "All",     "url": "angryip.org",
     "desc": "Fast and friendly network scanner with GUI. Scans IP ranges and ports."},
    {"id":  5, "name": "Netdiscover",    "cat": "Network Scanning",     "os": "Linux",   "url": "kali.org",
     "desc": "Active/passive ARP reconnaissance tool for network discovery."},

    # ── VULNERABILITY SCANNING ────────────────────────────────────────────────
    {"id":  6, "name": "OpenVAS",        "cat": "Vulnerability Scanner", "os": "Linux",  "url": "openvas.org",
     "desc": "Full-featured vulnerability scanner. Part of Greenbone Vulnerability Management."},
    {"id":  7, "name": "Nessus",         "cat": "Vulnerability Scanner", "os": "All",    "url": "tenable.com/nessus",
     "desc": "Industry-leading vulnerability assessment solution with 100,000+ plugins."},
    {"id":  8, "name": "Nikto",          "cat": "Web Scanner",           "os": "All",    "url": "cirt.net/nikto2",
     "desc": "Web server scanner that checks for dangerous files, outdated software, and misconfigurations."},
    {"id":  9, "name": "Nuclei",         "cat": "Vulnerability Scanner", "os": "All",    "url": "nuclei.projectdiscovery.io",
     "desc": "Fast, template-based vulnerability scanner with 3000+ community templates."},
    {"id": 10, "name": "Vuls",           "cat": "Vulnerability Scanner", "os": "Linux",  "url": "vuls.io",
     "desc": "Agentless vulnerability scanner for Linux/FreeBSD with CVE database integration."},

    # ── WEB APPLICATION ───────────────────────────────────────────────────────
    {"id": 11, "name": "Burp Suite",     "cat": "Web Application",       "os": "All",    "url": "portswigger.net/burp",
     "desc": "The leading web application security testing platform. Proxy, scanner, intruder, repeater."},
    {"id": 12, "name": "OWASP ZAP",      "cat": "Web Application",       "os": "All",    "url": "zaproxy.org",
     "desc": "Free, open-source web application security scanner maintained by OWASP."},
    {"id": 13, "name": "SQLMap",         "cat": "Web Application",       "os": "All",    "url": "sqlmap.org",
     "desc": "Automatic SQL injection and database takeover tool. Supports all major databases."},
    {"id": 14, "name": "XSSer",          "cat": "Web Application",       "os": "Linux",  "url": "xsser.03c8.net",
     "desc": "Automated XSS vulnerability detection and exploitation framework."},
    {"id": 15, "name": "Commix",         "cat": "Web Application",       "os": "All",    "url": "commixproject.com",
     "desc": "Automated command injection and exploitation tool for web applications."},
    {"id": 16, "name": "WPScan",         "cat": "Web Application",       "os": "All",    "url": "wpscan.com",
     "desc": "WordPress security scanner. Finds vulnerable plugins, themes, and users."},
    {"id": 17, "name": "Dirb",           "cat": "Web Application",       "os": "Linux",  "url": "dirb.sourceforge.net",
     "desc": "Web content scanner that brute-forces directories and files using wordlists."},
    {"id": 18, "name": "Gobuster",       "cat": "Web Application",       "os": "All",    "url": "github.com/OJ/gobuster",
     "desc": "Directory/file & DNS busting tool written in Go. Faster than Dirb."},
    {"id": 19, "name": "Ffuf",           "cat": "Web Application",       "os": "All",    "url": "github.com/ffuf/ffuf",
     "desc": "Fast web fuzzer written in Go. Used for directory discovery and parameter fuzzing."},
    {"id": 20, "name": "Wfuzz",          "cat": "Web Application",       "os": "All",    "url": "wfuzz.readthedocs.io",
     "desc": "Web application fuzzer for brute-forcing parameters, directories, and authentication."},

    # ── PASSWORD ATTACKS ──────────────────────────────────────────────────────
    {"id": 21, "name": "Hashcat",        "cat": "Password Cracking",     "os": "All",    "url": "hashcat.net",
     "desc": "World's fastest CPU/GPU-based password recovery tool. Supports 300+ hash types."},
    {"id": 22, "name": "John the Ripper","cat": "Password Cracking",     "os": "All",    "url": "openwall.com/john",
     "desc": "Classic password security auditing tool. Supports many hash and cipher types."},
    {"id": 23, "name": "Hydra",          "cat": "Password Cracking",     "os": "All",    "url": "github.com/vanhauser-thc/thc-hydra",
     "desc": "Fast network login cracker supporting 50+ protocols: SSH, FTP, HTTP, SMB, etc."},
    {"id": 24, "name": "Medusa",         "cat": "Password Cracking",     "os": "Linux",  "url": "foofus.net/goons/jmk/medusa",
     "desc": "Speedy, parallel, modular brute-force login auditing tool."},
    {"id": 25, "name": "CrackStation",   "cat": "Password Cracking",     "os": "Web",    "url": "crackstation.net",
     "desc": "Online hash cracker using massive pre-computed lookup tables (rainbow tables)."},
    {"id": 26, "name": "RainbowCrack",   "cat": "Password Cracking",     "os": "All",    "url": "project-rainbowcrack.com",
     "desc": "Hash cracker using rainbow table technique. Much faster than brute force."},
    {"id": 27, "name": "THC-Hydra",      "cat": "Password Cracking",     "os": "All",    "url": "github.com/vanhauser-thc/thc-hydra",
     "desc": "Parallelized login cracker supporting numerous protocols."},

    # ── WIRELESS ──────────────────────────────────────────────────────────────
    {"id": 28, "name": "Aircrack-ng",    "cat": "Wireless Security",     "os": "Linux",  "url": "aircrack-ng.org",
     "desc": "Complete suite for WiFi network security assessment. WEP/WPA/WPA2 cracking."},
    {"id": 29, "name": "Kismet",         "cat": "Wireless Security",     "os": "Linux",  "url": "kismetwireless.net",
     "desc": "Wireless network detector, sniffer, and intrusion detection system."},
    {"id": 30, "name": "Wifite",         "cat": "Wireless Security",     "os": "Linux",  "url": "github.com/derv82/wifite2",
     "desc": "Automated wireless attack tool. Attacks WEP, WPA, and WPS networks."},
    {"id": 31, "name": "Reaver",         "cat": "Wireless Security",     "os": "Linux",  "url": "github.com/t6x/reaver-wps-fork-t6x",
     "desc": "WPS brute-force attack tool to recover WPA/WPA2 passphrases."},
    {"id": 32, "name": "Fern WiFi Cracker","cat": "Wireless Security",   "os": "Linux",  "url": "github.com/savio-code/fern-wifi-cracker",
     "desc": "GUI-based wireless security auditing tool built with Python and Qt."},

    # ── EXPLOITATION ──────────────────────────────────────────────────────────
    {"id": 33, "name": "Metasploit",     "cat": "Exploitation",          "os": "All",    "url": "metasploit.com",
     "desc": "The world's most used penetration testing framework. 2000+ exploits, payloads, auxiliaries."},
    {"id": 34, "name": "BeEF",           "cat": "Exploitation",          "os": "Linux",  "url": "beefproject.com",
     "desc": "Browser Exploitation Framework. Focuses on web browser vulnerabilities."},
    {"id": 35, "name": "Exploit-DB",     "cat": "Exploitation",          "os": "Web",    "url": "exploit-db.com",
     "desc": "Archive of public exploits and vulnerable software. Maintained by Offensive Security."},
    {"id": 36, "name": "RouterSploit",   "cat": "Exploitation",          "os": "All",    "url": "github.com/threat9/routersploit",
     "desc": "Exploitation framework for embedded devices (routers, cameras, etc.)."},
    {"id": 37, "name": "SearchSploit",   "cat": "Exploitation",          "os": "Linux",  "url": "exploit-db.com/searchsploit",
     "desc": "Command-line search tool for Exploit-DB. Works offline."},

    # ── OSINT ─────────────────────────────────────────────────────────────────
    {"id": 38, "name": "Maltego",        "cat": "OSINT",                 "os": "All",    "url": "maltego.com",
     "desc": "Interactive data mining tool for link analysis and relationship mapping."},
    {"id": 39, "name": "theHarvester",   "cat": "OSINT",                 "os": "All",    "url": "github.com/laramies/theHarvester",
     "desc": "Gathers emails, names, subdomains, IPs from public sources (Google, Bing, Shodan)."},
    {"id": 40, "name": "Shodan",         "cat": "OSINT",                 "os": "Web",    "url": "shodan.io",
     "desc": "Search engine for Internet-connected devices. Finds cameras, servers, ICS systems."},
    {"id": 41, "name": "Recon-ng",       "cat": "OSINT",                 "os": "All",    "url": "github.com/lanmaster53/recon-ng",
     "desc": "Full-featured web reconnaissance framework with modular design."},
    {"id": 42, "name": "SpiderFoot",     "cat": "OSINT",                 "os": "All",    "url": "spiderfoot.net",
     "desc": "Automated OSINT tool that queries 100+ data sources for intelligence gathering."},
    {"id": 43, "name": "Amass",          "cat": "OSINT",                 "os": "All",    "url": "github.com/owasp-amass/amass",
     "desc": "In-depth attack surface mapping and asset discovery via DNS enumeration."},
    {"id": 44, "name": "Subfinder",      "cat": "OSINT",                 "os": "All",    "url": "github.com/projectdiscovery/subfinder",
     "desc": "Subdomain discovery tool using passive online sources."},
    {"id": 45, "name": "Hunter.io",      "cat": "OSINT",                 "os": "Web",    "url": "hunter.io",
     "desc": "Find email addresses associated with a domain. Useful for phishing simulations."},
    {"id": 46, "name": "Censys",         "cat": "OSINT",                 "os": "Web",    "url": "censys.io",
     "desc": "Internet-wide scanning platform for discovering internet assets and vulnerabilities."},
    {"id": 47, "name": "OSINT Framework","cat": "OSINT",                 "os": "Web",    "url": "osintframework.com",
     "desc": "Collection of OSINT tools organized by category. Essential reference for investigators."},

    # ── SNIFFING / MitM ───────────────────────────────────────────────────────
    {"id": 48, "name": "Wireshark",      "cat": "Network Sniffing",      "os": "All",    "url": "wireshark.org",
     "desc": "World's most popular network protocol analyzer. Captures and analyzes packets in real-time."},
    {"id": 49, "name": "tcpdump",        "cat": "Network Sniffing",      "os": "Unix",   "url": "tcpdump.org",
     "desc": "Powerful command-line packet analyzer. The backbone of network troubleshooting."},
    {"id": 50, "name": "Ettercap",       "cat": "Network Sniffing",      "os": "Linux",  "url": "ettercap-project.org",
     "desc": "Comprehensive suite for man-in-the-middle attacks on LAN networks."},
    {"id": 51, "name": "Bettercap",      "cat": "Network Sniffing",      "os": "All",    "url": "bettercap.org",
     "desc": "Swiss army knife for network attacks and monitoring. Successor to Ettercap."},
    {"id": 52, "name": "Arpspoof",       "cat": "Network Sniffing",      "os": "Linux",  "url": "kali.org",
     "desc": "ARP cache poisoning tool for intercepting traffic on switched networks."},
    {"id": 53, "name": "MITMProxy",      "cat": "Network Sniffing",      "os": "All",    "url": "mitmproxy.org",
     "desc": "Interactive HTTPS proxy for intercepting, modifying, and replaying HTTP traffic."},

    # ── FORENSICS ─────────────────────────────────────────────────────────────
    {"id": 54, "name": "Autopsy",        "cat": "Digital Forensics",     "os": "All",    "url": "sleuthkit.org/autopsy",
     "desc": "Digital forensics platform for analyzing hard drives and smartphones."},
    {"id": 55, "name": "Volatility",     "cat": "Digital Forensics",     "os": "All",    "url": "volatilityfoundation.org",
     "desc": "Advanced memory forensics framework for analyzing RAM dumps."},
    {"id": 56, "name": "Binwalk",        "cat": "Digital Forensics",     "os": "Linux",  "url": "github.com/ReFirmLabs/binwalk",
     "desc": "Firmware analysis tool for extracting and analyzing binary images."},
    {"id": 57, "name": "Foremost",       "cat": "Digital Forensics",     "os": "Linux",  "url": "foremost.sourceforge.net",
     "desc": "File carving tool that recovers deleted files based on file headers."},
    {"id": 58, "name": "ExifTool",       "cat": "Digital Forensics",     "os": "All",    "url": "exiftool.org",
     "desc": "Read, write, and edit metadata in images, audio, video, and documents."},
    {"id": 59, "name": "Steghide",       "cat": "Steganography",         "os": "All",    "url": "steghide.sourceforge.net",
     "desc": "Steganography tool that hides data in JPEG, BMP, WAV, and AU files."},
    {"id": 60, "name": "Stegsolve",      "cat": "Steganography",         "os": "All",    "url": "github.com/zardus/ctf-tools",
     "desc": "Image steganography analysis tool for CTF challenges."},

    # ── SOCIAL ENGINEERING ────────────────────────────────────────────────────
    {"id": 61, "name": "SET (Social-Engineer Toolkit)", "cat": "Social Engineering", "os": "Linux", "url": "trustedsec.com/tools/the-social-engineer-toolkit-set",
     "desc": "Open-source penetration testing framework for social engineering attacks."},
    {"id": 62, "name": "Gophish",        "cat": "Social Engineering",    "os": "All",    "url": "getgophish.com",
     "desc": "Open-source phishing framework for security awareness training campaigns."},
    {"id": 63, "name": "King Phisher",   "cat": "Social Engineering",    "os": "Linux",  "url": "github.com/rsmusllp/king-phisher",
     "desc": "Phishing campaign toolkit for testing and promoting user awareness."},
    {"id": 64, "name": "Lucy Security",  "cat": "Social Engineering",    "os": "Web",    "url": "lucysecurity.com",
     "desc": "Security awareness platform with phishing simulation capabilities."},

    # ── CRYPTOGRAPHY ──────────────────────────────────────────────────────────
    {"id": 65, "name": "OpenSSL",        "cat": "Cryptography",          "os": "All",    "url": "openssl.org",
     "desc": "Robust toolkit for TLS/SSL protocols and general cryptography."},
    {"id": 66, "name": "GPG",            "cat": "Cryptography",          "os": "All",    "url": "gnupg.org",
     "desc": "GNU Privacy Guard — encrypt and sign data and communications."},
    {"id": 67, "name": "CyberChef",      "cat": "Cryptography",          "os": "Web",    "url": "gchq.github.io/CyberChef",
     "desc": "'The Cyber Swiss Army Knife' — encode, decode, encrypt, analyze data in browser."},
    {"id": 68, "name": "Cryptool",       "cat": "Cryptography",          "os": "All",    "url": "cryptool.org",
     "desc": "Educational tool for learning cryptographic algorithms and protocols."},

    # ── REVERSE ENGINEERING ───────────────────────────────────────────────────
    {"id": 69, "name": "Ghidra",         "cat": "Reverse Engineering",   "os": "All",    "url": "ghidra-sre.org",
     "desc": "NSA's free software reverse engineering suite. Disassembler and decompiler."},
    {"id": 70, "name": "IDA Pro",        "cat": "Reverse Engineering",   "os": "All",    "url": "hex-rays.com/ida-pro",
     "desc": "Industry-standard disassembler and debugger for binary analysis."},
    {"id": 71, "name": "Radare2",        "cat": "Reverse Engineering",   "os": "All",    "url": "radare.org",
     "desc": "Open-source reverse engineering framework and command-line toolset."},
    {"id": 72, "name": "x64dbg",         "cat": "Reverse Engineering",   "os": "Windows","url": "x64dbg.com",
     "desc": "Open-source x64/x32 debugger for Windows. Great for malware analysis."},
    {"id": 73, "name": "OllyDbg",        "cat": "Reverse Engineering",   "os": "Windows","url": "ollydbg.de",
     "desc": "32-bit assembler-level debugger for Windows. Classic malware analysis tool."},

    # ── MOBILE SECURITY ───────────────────────────────────────────────────────
    {"id": 74, "name": "MobSF",          "cat": "Mobile Security",       "os": "All",    "url": "mobsf.live",
     "desc": "Mobile Security Framework for automated static and dynamic analysis of mobile apps."},
    {"id": 75, "name": "Drozer",         "cat": "Mobile Security",       "os": "All",    "url": "github.com/WithSecureLabs/drozer",
     "desc": "Android security assessment framework for testing apps and devices."},
    {"id": 76, "name": "Frida",          "cat": "Mobile Security",       "os": "All",    "url": "frida.re",
     "desc": "Dynamic instrumentation toolkit for developers, reverse engineers, and security researchers."},
    {"id": 77, "name": "APKTool",        "cat": "Mobile Security",       "os": "All",    "url": "ibotpeaches.github.io/Apktool",
     "desc": "Tool for reverse engineering Android APK files. Decompile and recompile."},
    {"id": 78, "name": "jadx",           "cat": "Mobile Security",       "os": "All",    "url": "github.com/skylot/jadx",
     "desc": "Dex to Java decompiler. Produces Java source code from Android Dex and APK files."},

    # ── CLOUD SECURITY ────────────────────────────────────────────────────────
    {"id": 79, "name": "ScoutSuite",     "cat": "Cloud Security",        "os": "All",    "url": "github.com/nccgroup/ScoutSuite",
     "desc": "Multi-cloud security auditing tool for AWS, Azure, GCP, and more."},
    {"id": 80, "name": "Prowler",        "cat": "Cloud Security",        "os": "All",    "url": "github.com/prowler-cloud/prowler",
     "desc": "AWS security assessment tool based on CIS benchmarks and AWS best practices."},
    {"id": 81, "name": "Pacu",           "cat": "Cloud Security",        "os": "All",    "url": "github.com/RhinoSecurityLabs/pacu",
     "desc": "AWS exploitation framework for testing the security of Amazon Web Services."},
    {"id": 82, "name": "CloudMapper",    "cat": "Cloud Security",        "os": "All",    "url": "github.com/duo-labs/cloudmapper",
     "desc": "Analyzes AWS environments to create network diagrams and find security issues."},

    # ── REPORTING & DOCUMENTATION ─────────────────────────────────────────────
    {"id": 83, "name": "Dradis",         "cat": "Reporting",             "os": "All",    "url": "dradisframework.com",
     "desc": "Collaboration and reporting platform for security assessments."},
    {"id": 84, "name": "Faraday",        "cat": "Reporting",             "os": "Linux",  "url": "faradaysec.com",
     "desc": "Collaborative penetration test and vulnerability management platform."},
    {"id": 85, "name": "PwnDoc",         "cat": "Reporting",             "os": "All",    "url": "github.com/pwndoc/pwndoc",
     "desc": "Pentest reporting application for generating professional reports."},

    # ── LINUX DISTROS ─────────────────────────────────────────────────────────
    {"id": 86, "name": "Kali Linux",     "cat": "Security OS",           "os": "Linux",  "url": "kali.org",
     "desc": "Debian-based distro with 600+ pre-installed security tools. Industry standard for pentesters."},
    {"id": 87, "name": "Parrot OS",      "cat": "Security OS",           "os": "Linux",  "url": "parrotsec.org",
     "desc": "Security-focused Debian distro. Lighter than Kali, great for privacy and development."},
    {"id": 88, "name": "BlackArch",      "cat": "Security OS",           "os": "Linux",  "url": "blackarch.org",
     "desc": "Arch Linux-based distro with 2800+ security tools. For advanced users."},

    # ── ADDITIONAL TOOLS ──────────────────────────────────────────────────────
    {"id": 89, "name": "Netcat",         "cat": "Network Utility",       "os": "All",    "url": "netcat.sourceforge.net",
     "desc": "'Swiss army knife' of networking. Read/write data across network connections."},
    {"id": 90, "name": "Socat",          "cat": "Network Utility",       "os": "Unix",   "url": "dest-unreach.org/socat",
     "desc": "Multipurpose relay for bidirectional data transfer between two independent data channels."},
    {"id": 91, "name": "Proxychains",    "cat": "Anonymity",             "os": "Linux",  "url": "proxychains.sourceforge.net",
     "desc": "Forces any TCP connection through SOCKS4/5 or HTTP proxies for anonymization."},
    {"id": 92, "name": "Tor",            "cat": "Anonymity",             "os": "All",    "url": "torproject.org",
     "desc": "Anonymity network that routes traffic through encrypted relays worldwide."},
    {"id": 93, "name": "Snort",          "cat": "IDS/IPS",               "os": "All",    "url": "snort.org",
     "desc": "Open-source intrusion detection and prevention system (IDS/IPS)."},
    {"id": 94, "name": "Suricata",       "cat": "IDS/IPS",               "os": "All",    "url": "suricata.io",
     "desc": "High-performance network IDS, IPS, and network security monitoring engine."},
    {"id": 95, "name": "YARA",           "cat": "Malware Analysis",      "os": "All",    "url": "virustotal.github.io/yara",
     "desc": "Pattern-matching tool for malware researchers to identify and classify malware."},
    {"id": 96, "name": "Cuckoo Sandbox", "cat": "Malware Analysis",      "os": "Linux",  "url": "cuckoosandbox.org",
     "desc": "Automated malware analysis system. Runs suspicious files in an isolated environment."},
    {"id": 97, "name": "VirusTotal",     "cat": "Malware Analysis",      "os": "Web",    "url": "virustotal.com",
     "desc": "Analyzes files and URLs for malware using 70+ antivirus engines."},
    {"id": 98, "name": "OWASP Top 10",   "cat": "Reference",             "os": "Web",    "url": "owasp.org/www-project-top-ten",
     "desc": "Standard awareness document for web application security risks. Essential reading."},
    {"id": 99, "name": "HaveIBeenPwned", "cat": "Breach Intelligence",   "os": "Web",    "url": "haveibeenpwned.com",
     "desc": "Check if email addresses or passwords have been exposed in data breaches."},
    {"id":100, "name": "CVE Database",   "cat": "Vulnerability Intel",   "os": "Web",    "url": "cve.mitre.org",
     "desc": "Common Vulnerabilities and Exposures — the standard reference for known vulnerabilities."},
]

CATEGORIES = sorted(set(t["cat"] for t in TOOLS_DATABASE))

class ToolsDatabase:
    def run(self):
        while True:
            console.print(Panel.fit(
                "[bold white]📚  AKATSUKI TOOLS DATABASE[/bold white]\n"
                f"[dim]  {len(TOOLS_DATABASE)} Ethical Hacking Tools | {len(CATEGORIES)} Categories[/dim]",
                border_style="white"
            ))

            tbl = Table(box=box.SIMPLE, show_header=False)
            tbl.add_column("OPT", style="bold yellow", width=5)
            tbl.add_column("ACTION", style="bold white")
            tbl.add_row("1", "Browse all tools")
            tbl.add_row("2", "Browse by category")
            tbl.add_row("3", "Search by name / keyword")
            tbl.add_row("0", "Back to Main Menu")
            console.print(tbl)

            choice = Prompt.ask("\n  Select")
            if choice == "0": break
            elif choice == "1": self._browse_all()
            elif choice == "2": self._browse_by_category()
            elif choice == "3": self._search()
            else: console.print("[red]  [!] Invalid option.[/red]")

    def _browse_all(self):
        tbl = Table(
            title=f"[white]All {len(TOOLS_DATABASE)} Ethical Hacking Tools[/white]",
            box=box.ROUNDED, border_style="white"
        )
        tbl.add_column("ID",       style="bold yellow", justify="center", width=5)
        tbl.add_column("NAME",     style="bold white",  width=22)
        tbl.add_column("CATEGORY", style="bold cyan",   width=22)
        tbl.add_column("OS",       style="dim",         width=10)
        tbl.add_column("DESCRIPTION", style="dim",      width=45)

        for t in TOOLS_DATABASE:
            tbl.add_row(str(t["id"]), t["name"], t["cat"], t["os"], t["desc"][:45])

        console.print("\n"); console.print(tbl)
        input("\n  Press Enter to return...")

    def _browse_by_category(self):
        console.print("\n  [bold cyan]Categories:[/bold cyan]")
        for i, cat in enumerate(CATEGORIES, 1):
            count = sum(1 for t in TOOLS_DATABASE if t["cat"] == cat)
            console.print(f"  [yellow]{i:2}.[/yellow] {cat} [dim]({count} tools)[/dim]")

        choice = Prompt.ask("\n  Category number")
        try:
            cat = CATEGORIES[int(choice) - 1]
            tools = [t for t in TOOLS_DATABASE if t["cat"] == cat]

            tbl = Table(title=f"[cyan]{cat}[/cyan]", box=box.ROUNDED, border_style="cyan")
            tbl.add_column("NAME", style="bold white",  width=22)
            tbl.add_column("OS",   style="dim",         width=10)
            tbl.add_column("URL",  style="bold blue",   width=40)
            tbl.add_column("DESCRIPTION", style="dim",  width=50)

            for t in tools:
                tbl.add_row(t["name"], t["os"], t["url"], t["desc"][:50])

            console.print("\n"); console.print(tbl)
        except (ValueError, IndexError):
            console.print("[red]  [!] Invalid selection.[/red]")

        input("\n  Press Enter to return...")

    def _search(self):
        query = Prompt.ask("  Search keyword").lower()
        results = [t for t in TOOLS_DATABASE
                   if query in t["name"].lower() or query in t["desc"].lower() or query in t["cat"].lower()]

        if results:
            tbl = Table(title=f"[white]Search: '{query}' — {len(results)} result(s)[/white]",
                        box=box.ROUNDED, border_style="white")
            tbl.add_column("NAME",     style="bold white",  width=22)
            tbl.add_column("CATEGORY", style="bold cyan",   width=22)
            tbl.add_column("URL",      style="bold blue",   width=35)
            tbl.add_column("DESC",     style="dim",         width=45)
            for t in results:
                tbl.add_row(t["name"], t["cat"], t["url"], t["desc"][:45])
            console.print("\n"); console.print(tbl)
        else:
            console.print(f"[yellow]  No tools found matching '{query}'.[/yellow]")

        input("\n  Press Enter to return...")
