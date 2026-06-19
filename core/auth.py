#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Akatsuki — Authentication Module
"""

import hashlib
import time
import getpass
from rich.console import Console
from rich.panel import Panel

console = Console()

# SHA-256 hash of "2011"
_SECRET = hashlib.sha256(b"2011").hexdigest()
MAX_ATTEMPTS = 3

def authenticate() -> bool:
    console.print(Panel.fit(
        "[bold red]  🔐  AKATSUKI ACCESS CONTROL[/bold red]\n"
        "[dim]  Enter your access code to proceed.[/dim]",
        border_style="red"
    ))

    for attempt in range(1, MAX_ATTEMPTS + 1):
        try:
            pwd = getpass.getpass(f"\n  [Attempt {attempt}/{MAX_ATTEMPTS}] Access Code: ")
        except (KeyboardInterrupt, EOFError):
            console.print("\n[red]  [!] Interrupted.[/red]")
            return False

        if hashlib.sha256(pwd.encode()).hexdigest() == _SECRET:
            console.print("\n[bold green]  [+] ACCESS GRANTED — Welcome to Akatsuki.[/bold green]")
            time.sleep(0.6)
            return True
        else:
            remaining = MAX_ATTEMPTS - attempt
            if remaining > 0:
                console.print(f"[bold red]  [-] Wrong code. {remaining} attempt(s) remaining.[/bold red]")
                time.sleep(1)

    console.print("[bold red on white]  [!] MAX ATTEMPTS REACHED — Access Denied.[/bold red on white]")
    return False
