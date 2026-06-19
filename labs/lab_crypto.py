#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Akatsuki — Cryptography Lab
Tools: Caesar cipher, Base64, XOR, AES (Fernet), Hash tools, ROT13
"""

import base64
import hashlib
import os
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt, IntPrompt
from rich import box

console = Console()

def caesar_cipher(session):
    console.print(Panel.fit("[bold purple]🔐  CAESAR CIPHER[/bold purple]", border_style="purple"))
    text   = Prompt.ask("  Text")
    shift  = IntPrompt.ask("  Shift (1-25)", default=13)
    action = Prompt.ask("  Action", choices=["encrypt","decrypt"], default="encrypt")

    if action == "decrypt": shift = -shift

    result = ""
    for c in text:
        if c.isalpha():
            base = ord('A') if c.isupper() else ord('a')
            result += chr((ord(c) - base + shift) % 26 + base)
        else:
            result += c

    console.print(f"\n  [bold green]Result:[/bold green] [white]{result}[/white]")
    session.add_result("Crypto", "Caesar Cipher", text[:20], "Done", result[:30])
    input("\n  Press Enter to return...")

def base64_tool(session):
    console.print(Panel.fit("[bold purple]📦  BASE64 ENCODE / DECODE[/bold purple]", border_style="purple"))
    text   = Prompt.ask("  Text")
    action = Prompt.ask("  Action", choices=["encode","decode"], default="encode")

    try:
        if action == "encode":
            result = base64.b64encode(text.encode()).decode()
        else:
            result = base64.b64decode(text.encode()).decode()
        console.print(f"\n  [bold green]Result:[/bold green] [white]{result}[/white]")
        session.add_result("Crypto", "Base64", text[:20], "Done", result[:30])
    except Exception as e:
        console.print(f"[red]  [!] {e}[/red]")

    input("\n  Press Enter to return...")

def xor_cipher(session):
    console.print(Panel.fit("[bold purple]⊕  XOR CIPHER[/bold purple]", border_style="purple"))
    text = Prompt.ask("  Text")
    key  = Prompt.ask("  Key (single character or string)")

    result = ""
    for i, c in enumerate(text):
        result += chr(ord(c) ^ ord(key[i % len(key)]))

    encoded = base64.b64encode(result.encode('latin-1')).decode()
    console.print(f"\n  [bold green]XOR Result (Base64):[/bold green] [white]{encoded}[/white]")
    session.add_result("Crypto", "XOR Cipher", text[:20], "Done", encoded[:30])
    input("\n  Press Enter to return...")

def rot13_tool(session):
    console.print(Panel.fit("[bold purple]🔄  ROT13[/bold purple]", border_style="purple"))
    text = Prompt.ask("  Text")
    import codecs
    result = codecs.encode(text, 'rot_13')
    console.print(f"\n  [bold green]ROT13:[/bold green] [white]{result}[/white]")
    session.add_result("Crypto", "ROT13", text[:20], "Done", result[:30])
    input("\n  Press Enter to return...")

def fernet_encrypt(session):
    console.print(Panel.fit("[bold purple]🔒  AES ENCRYPTION (Fernet)[/bold purple]", border_style="purple"))
    try:
        from cryptography.fernet import Fernet
        action = Prompt.ask("  Action", choices=["encrypt","decrypt","generate-key"], default="encrypt")

        if action == "generate-key":
            key = Fernet.generate_key()
            console.print(f"\n  [bold green]Generated Key:[/bold green] [white]{key.decode()}[/white]")
            console.print("  [dim]Save this key securely — you need it to decrypt.[/dim]")

        elif action == "encrypt":
            key  = Prompt.ask("  Key (or press Enter to generate)").strip()
            if not key:
                key = Fernet.generate_key()
                console.print(f"  [dim]Generated key: {key.decode()}[/dim]")
            else:
                key = key.encode()
            text = Prompt.ask("  Text to encrypt")
            f    = Fernet(key)
            enc  = f.encrypt(text.encode())
            console.print(f"\n  [bold green]Encrypted:[/bold green] [white]{enc.decode()}[/white]")

        elif action == "decrypt":
            key  = Prompt.ask("  Key").strip().encode()
            enc  = Prompt.ask("  Encrypted text").strip().encode()
            f    = Fernet(key)
            dec  = f.decrypt(enc)
            console.print(f"\n  [bold green]Decrypted:[/bold green] [white]{dec.decode()}[/white]")

        session.add_result("Crypto", "Fernet AES", action, "Done", "")
    except ImportError:
        console.print("[red]  [!] cryptography library not installed. Run: pip install cryptography[/red]")
    except Exception as e:
        console.print(f"[red]  [!] {e}[/red]")

    input("\n  Press Enter to return...")

def hash_comparison(session):
    console.print(Panel.fit("[bold purple]🔍  HASH COMPARISON (File Integrity)[/bold purple]", border_style="purple"))
    console.print("[dim]  Compare two hashes to verify file integrity.[/dim]\n")

    h1 = Prompt.ask("  Hash 1").strip().lower()
    h2 = Prompt.ask("  Hash 2").strip().lower()

    if h1 == h2:
        console.print("\n  [bold green]✔ MATCH — Hashes are identical. File integrity verified.[/bold green]")
    else:
        console.print("\n  [bold red]✗ MISMATCH — Hashes differ! File may be tampered or corrupted.[/bold red]")
        # Show diff
        diff_pos = [i for i in range(min(len(h1),len(h2))) if h1[i] != h2[i]]
        console.print(f"  [dim]First difference at position: {diff_pos[0] if diff_pos else 'N/A'}[/dim]")

    session.add_result("Crypto", "Hash Comparison", "Two hashes", "Done", "")
    input("\n  Press Enter to return...")

class CryptoLab:
    def __init__(self, session): self.session = session
    def run(self):
        TOOLS = {
            "1": ("Caesar Cipher",         caesar_cipher),
            "2": ("Base64 Encode/Decode",  base64_tool),
            "3": ("XOR Cipher",            xor_cipher),
            "4": ("ROT13",                 rot13_tool),
            "5": ("AES Encryption (Fernet)", fernet_encrypt),
            "6": ("Hash Comparison",       hash_comparison),
        }
        while True:
            console.print(Panel.fit("[bold purple]🔒  CRYPTOGRAPHY LAB[/bold purple]", border_style="purple"))
            tbl = Table(box=box.SIMPLE, show_header=False)
            tbl.add_column("OPT", style="bold yellow", width=5)
            tbl.add_column("TOOL", style="bold white")
            for k, (name, _) in TOOLS.items(): tbl.add_row(k, name)
            tbl.add_row("0", "Back to Main Menu")
            console.print(tbl)
            choice = Prompt.ask("\n  Select tool")
            if choice == "0": break
            elif choice in TOOLS: TOOLS[choice][1](self.session)
            else: console.print("[red]  [!] Invalid option.[/red]")
