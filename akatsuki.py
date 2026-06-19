#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
 █████╗ ██╗  ██╗ █████╗ ████████╗███████╗██╗   ██╗██╗  ██╗██╗
██╔══██╗██║ ██╔╝██╔══██╗╚══██╔══╝██╔════╝██║   ██║██║ ██╔╝██║
███████║█████╔╝ ███████║   ██║   ███████╗██║   ██║█████╔╝ ██║
██╔══██║██╔═██╗ ██╔══██║   ██║   ╚════██║██║   ██║██╔═██╗ ██║
██║  ██║██║  ██╗██║  ██║   ██║   ███████║╚██████╔╝██║  ██╗██║
╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝   ╚═╝   ╚══════╝ ╚═════╝ ╚═╝  ╚═╝╚═╝
"""

import sys
import os
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from core.auth       import authenticate
from core.banner     import show_banner
from core.menu       import show_main_menu
from core.session    import Session

from labs.lab_network    import NetworkLab
from labs.lab_web        import WebLab
from labs.lab_password   import PasswordLab
from labs.lab_osint      import OsintLab
from labs.lab_social     import SocialLab
from labs.lab_phishing   import PhishingLab
from labs.lab_crypto     import CryptoLab
from labs.lab_forensics  import ForensicsLab
from modules.tools_db    import ToolsDatabase
from modules.report      import ReportGenerator
from core.certificate    import issue_certificate
from rich.console        import Console

console = Console()

def main():
    os.system('clear' if os.name == 'posix' else 'cls')
    show_banner()

    if not authenticate():
        console.print("\n[bold red]  [!] Access Denied. Exiting...[/bold red]\n")
        sys.exit(1)

    session = Session()

    LABS = {
        "1": ("Network Labs",           NetworkLab),
        "2": ("Web Application Labs",   WebLab),
        "3": ("Password Labs",          PasswordLab),
        "4": ("OSINT Labs",             OsintLab),
        "5": ("Social Media Labs",      SocialLab),
        "6": ("Phishing Awareness",     PhishingLab),
        "7": ("Cryptography Labs",      CryptoLab),
        "8": ("Forensics Labs",         ForensicsLab),
    }

    while True:
        show_main_menu()
        choice = console.input("\n[bold red]  akatsuki[/bold red][white]@[/white][bold cyan]lab[/bold cyan] [bold white]~#[/bold white] ").strip()

        if choice in LABS:
            name, LabClass = LABS[choice]
            lab = LabClass(session)
            lab.run()

        elif choice == "9":
            db = ToolsDatabase()
            db.run()

        elif choice == "10":
            rg = ReportGenerator(session)
            rg.generate()

        elif choice == "11":
            issue_certificate()

        elif choice == "0" or choice.lower() in ["exit", "quit", "q"]:
            console.print("\n[bold red]  [*] Akatsuki signing off... Stay ethical. 🔴[/bold red]\n")
            break

        else:
            console.print("[bold red]  [!] Invalid option.[/bold red]")

if __name__ == "__main__":
    main()
