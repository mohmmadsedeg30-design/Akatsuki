#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Akatsuki — Ethical Certificate
"""

import datetime
import os
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt, Confirm

console = Console()

CERT = """
╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║   ██████╗███████╗██████╗ ████████╗██╗███████╗██╗ ██████╗ █████╗ ████████╗  ║
║  ██╔════╝██╔════╝██╔══██╗╚══██╔══╝██║██╔════╝██║██╔════╝██╔══██╗╚══██╔══╝  ║
║  ██║     █████╗  ██████╔╝   ██║   ██║█████╗  ██║██║     ███████║   ██║     ║
║  ██║     ██╔══╝  ██╔══██╗   ██║   ██║██╔══╝  ██║██║     ██╔══██║   ██║     ║
║  ╚██████╗███████╗██║  ██║   ██║   ██║██║     ██║╚██████╗██║  ██║   ██║     ║
║   ╚═════╝╚══════╝╚═╝  ╚═╝   ╚═╝   ╚═╝╚═╝     ╚═╝ ╚═════╝╚═╝  ╚═╝   ╚═╝     ║
║                                                                              ║
║              🏆  ETHICAL HACKING COMPLETION CERTIFICATE  🏆                  ║
║                         Powered by AKATSUKI v3.0                             ║
║                                                                              ║
╠══════════════════════════════════════════════════════════════════════════════╣
║                                                                              ║
║  This certifies that:                                                        ║
║                                                                              ║
║      ➤  {name:<71}║
║                                                                              ║
║  Has successfully completed the Akatsuki Ethical Hacking Labs and            ║
║  demonstrated full commitment to responsible security research.              ║
║                                                                              ║
║  Labs Completed:                                                             ║
║    ✔ Network Security      ✔ Web Application Security                        ║
║    ✔ Password Security     ✔ OSINT Techniques                                ║
║    ✔ Social Media Safety   ✔ Phishing Awareness                              ║
║    ✔ Cryptography          ✔ Digital Forensics                               ║
║                                                                              ║
║  Date Issued : {date:<61}║
║  Cert ID     : {cert_id:<61}║
║                                                                              ║
╠══════════════════════════════════════════════════════════════════════════════╣
║                                                                              ║
║  ETHICAL PLEDGE:                                                             ║
║  "I pledge to use this knowledge exclusively for defensive and educational   ║
║   purposes, never to harm systems or violate the privacy of others."         ║
║                                                                              ║
║                     🔴  AKATSUKI ETHICAL HACKING TEAM  🔴                    ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

def issue_certificate():
    console.print(Panel.fit(
        "[bold red]🏆  ETHICAL CERTIFICATE ISSUANCE[/bold red]",
        border_style="red"
    ))

    console.print(Panel(
        "[bold white]ETHICAL PLEDGE — Read carefully before proceeding:[/bold white]\n\n"
        "  1. I will use this knowledge ONLY for authorized testing and education.\n"
        "  2. I will NEVER access systems without explicit written permission.\n"
        "  3. I will report vulnerabilities responsibly (Responsible Disclosure).\n"
        "  4. I will respect the privacy and data of all individuals.\n"
        "  5. I will comply with all applicable cybercrime laws.",
        border_style="yellow",
        title="[bold yellow]⚖  The Pledge[/bold yellow]"
    ))

    agree = Confirm.ask("\n  [bold cyan]Do you agree to this ethical pledge?[/bold cyan]")
    if not agree:
        console.print("[bold red]  [!] Certificate not issued — pledge not accepted.[/bold red]")
        return

    name = Prompt.ask("  [bold white]Enter your full name[/bold white]")
    now  = datetime.datetime.now()
    cert_id = f"AKT-{now.strftime('%Y%m%d')}-{abs(hash(name)) % 99999:05d}"

    cert_text = CERT.format(
        name=name,
        date=now.strftime("%Y-%m-%d %H:%M UTC"),
        cert_id=cert_id
    )

    console.print(f"\n[bold red]{cert_text}[/bold red]")

    fname = f"akatsuki_cert_{name.replace(' ', '_')}_{now.strftime('%Y%m%d')}.txt"
    with open(fname, "w", encoding="utf-8") as f:
        f.write(cert_text)

    console.print(f"[bold green]  [+] Certificate saved → {fname}[/bold green]")
    input("\n  Press Enter to return...")
