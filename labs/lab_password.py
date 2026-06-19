#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Akatsuki — Password Security Lab
Tools: Strength checker, Entropy calc, Hash identifier, Hash cracker,
       Wordlist generator, Password policy auditor, Bcrypt/MD5/SHA tools
"""

import hashlib
import math
import re
import string
import random
import itertools
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt, IntPrompt, Confirm
from rich import box

console = Console()

COMMON_PASSWORDS = set([
    "123456","password","123456789","12345678","12345","1234567","1234567890",
    "qwerty","abc123","111111","123123","admin","letmein","welcome","monkey",
    "dragon","master","sunshine","princess","football","iloveyou","1234",
    "000000","superman","batman","trustno1","shadow","michael","jessica",
    "password1","qwerty123","1q2w3e4r","superman","hello","charlie","donald",
])

HASH_SIGNATURES = {
    32:  ["MD5", "NTLM"],
    40:  ["SHA-1", "MySQL 4.1+"],
    56:  ["SHA-224"],
    64:  ["SHA-256", "Keccak-256"],
    96:  ["SHA-384"],
    128: ["SHA-512", "Whirlpool"],
}

# ─── Password Strength Checker ────────────────────────────────────────────────
def strength_checker(session):
    console.print(Panel.fit(
        "[bold yellow]🔑  PASSWORD STRENGTH CHECKER[/bold yellow]\n"
        "[dim]Do NOT enter your real password — use a test one.[/dim]",
        border_style="yellow"
    ))

    pwd = Prompt.ask("  Enter password to test", password=False)

    checks = {
        "Length ≥ 8":          len(pwd) >= 8,
        "Length ≥ 12":         len(pwd) >= 12,
        "Length ≥ 16":         len(pwd) >= 16,
        "Lowercase letters":   bool(re.search(r'[a-z]', pwd)),
        "Uppercase letters":   bool(re.search(r'[A-Z]', pwd)),
        "Digits":              bool(re.search(r'[0-9]', pwd)),
        "Special characters":  bool(re.search(r'[^a-zA-Z0-9]', pwd)),
        "Not a common password": pwd.lower() not in COMMON_PASSWORDS,
        "No sequential pattern": not bool(re.search(r'(012|123|234|345|456|789|abc|qwe|asd)', pwd.lower())),
        "No repeated chars":   not bool(re.search(r'(.)\1{2,}', pwd)),
    }

    score = sum(checks.values())

    # Entropy
    charset = 0
    if re.search(r'[a-z]', pwd): charset += 26
    if re.search(r'[A-Z]', pwd): charset += 26
    if re.search(r'[0-9]', pwd): charset += 10
    if re.search(r'[^a-zA-Z0-9]', pwd): charset += 32
    entropy = len(pwd) * math.log2(charset) if charset else 0

    # Crack time estimate (1B guesses/sec)
    combos = 2 ** entropy
    secs   = combos / 1_000_000_000
    if secs < 1:        crack = "< 1 second"
    elif secs < 60:     crack = f"{secs:.1f} seconds"
    elif secs < 3600:   crack = f"{secs/60:.1f} minutes"
    elif secs < 86400:  crack = f"{secs/3600:.1f} hours"
    elif secs < 3.15e7: crack = f"{secs/86400:.1f} days"
    else:               crack = f"{secs/3.15e7:.2e} years"

    tbl = Table(title="[yellow]Password Analysis[/yellow]", box=box.ROUNDED, border_style="yellow")
    tbl.add_column("CHECK",   style="bold white", width=30)
    tbl.add_column("RESULT",  justify="center",   width=12)

    for check, passed in checks.items():
        tbl.add_row(check, "[bold green]✔ PASS[/bold green]" if passed else "[bold red]✗ FAIL[/bold red]")

    console.print("\n"); console.print(tbl)

    pct = int(score / len(checks) * 100)
    color = "green" if pct >= 80 else "yellow" if pct >= 50 else "red"
    rating = "STRONG" if pct >= 80 else "MEDIUM" if pct >= 50 else "WEAK"

    console.print(f"\n  [bold {color}]Score: {pct}% — {rating}[/bold {color}]")
    console.print(f"  Entropy:    [cyan]{entropy:.1f} bits[/cyan]")
    console.print(f"  Crack time: [cyan]{crack}[/cyan] (@ 1B guesses/sec)")

    session.add_result("Password", "Strength Checker", "***", "Done", f"{pct}% — {rating}")
    input("\n  Press Enter to return...")

# ─── Hash Identifier ─────────────────────────────────────────────────────────
def hash_identifier(session):
    console.print(Panel.fit("[bold yellow]#  HASH IDENTIFIER[/bold yellow]", border_style="yellow"))
    h = Prompt.ask("  Enter hash string").strip()

    length = len(h)
    possible = HASH_SIGNATURES.get(length, [])

    tbl = Table(title="[yellow]Hash Analysis[/yellow]", box=box.ROUNDED, border_style="yellow")
    tbl.add_column("Field",  style="bold yellow", width=20)
    tbl.add_column("Value",  style="bold white",  width=50)

    tbl.add_row("Hash",          h[:64])
    tbl.add_row("Length",        str(length))
    tbl.add_row("Hex chars",     "Yes" if all(c in "0123456789abcdefABCDEF" for c in h) else "No")
    tbl.add_row("Possible types", ", ".join(possible) if possible else "Unknown / Custom")

    console.print("\n"); console.print(tbl)

    if possible:
        console.print(f"\n  [bold green]  Likely: {possible[0]}[/bold green]")

    session.add_result("Password", "Hash Identifier", h[:16]+"...", "Done", ", ".join(possible))
    input("\n  Press Enter to return...")

# ─── Hash Generator ───────────────────────────────────────────────────────────
def hash_generator(session):
    console.print(Panel.fit("[bold yellow]🔐  HASH GENERATOR[/bold yellow]", border_style="yellow"))
    text = Prompt.ask("  Enter text to hash")

    algos = {
        "MD5":     hashlib.md5(text.encode()).hexdigest(),
        "SHA-1":   hashlib.sha1(text.encode()).hexdigest(),
        "SHA-224": hashlib.sha224(text.encode()).hexdigest(),
        "SHA-256": hashlib.sha256(text.encode()).hexdigest(),
        "SHA-384": hashlib.sha384(text.encode()).hexdigest(),
        "SHA-512": hashlib.sha512(text.encode()).hexdigest(),
    }

    tbl = Table(title="[yellow]Hash Results[/yellow]", box=box.ROUNDED, border_style="yellow")
    tbl.add_column("ALGORITHM", style="bold yellow", width=12)
    tbl.add_column("HASH",      style="bold white",  width=70)

    for algo, h in algos.items():
        tbl.add_row(algo, h)

    console.print("\n"); console.print(tbl)
    session.add_result("Password", "Hash Generator", text[:20], "Done", "")
    input("\n  Press Enter to return...")

# ─── Dictionary Hash Cracker ─────────────────────────────────────────────────
def hash_cracker(session):
    console.print(Panel.fit(
        "[bold yellow]💥  DICTIONARY HASH CRACKER[/bold yellow]\n"
        "[dim]Attempts to crack a hash using a built-in wordlist.[/dim]",
        border_style="yellow"
    ))

    target = Prompt.ask("  Enter hash to crack").strip().lower()
    algo   = Prompt.ask("  Algorithm", choices=["md5","sha1","sha256"], default="md5")

    # Built-in wordlist (top 200 common passwords + variations)
    base_words = list(COMMON_PASSWORDS) + [
        "pass", "test", "hello", "world", "login", "root", "toor",
        "admin123", "password123", "letmein1", "welcome1", "abc",
        "qwerty1", "pass123", "test123", "user", "guest", "default",
        "changeme", "secret", "hunter2", "baseball", "soccer",
        "hockey", "dallas", "harley", "ranger", "jordan", "eagle1",
    ]
    # Add common variations
    wordlist = set(base_words)
    for w in base_words:
        wordlist.add(w + "1")
        wordlist.add(w + "123")
        wordlist.add(w.capitalize())

    console.print(f"\n  [cyan]Trying {len(wordlist)} words...[/cyan]\n")

    hash_func = {"md5": hashlib.md5, "sha1": hashlib.sha1, "sha256": hashlib.sha256}[algo]

    cracked = None
    for word in wordlist:
        if hash_func(word.encode()).hexdigest() == target:
            cracked = word
            break

    if cracked:
        console.print(f"[bold green]  [+] CRACKED! Hash: {target} → Password: [bold white]{cracked}[/bold white][/bold green]")
        session.add_result("Password", "Hash Cracker", target[:16]+"...", "Cracked", cracked)
    else:
        console.print(f"[bold red]  [-] Not found in wordlist. Try a larger dictionary.[/bold red]")
        session.add_result("Password", "Hash Cracker", target[:16]+"...", "Not Found", "")

    input("\n  Press Enter to return...")

# ─── Password Generator ───────────────────────────────────────────────────────
def password_generator(session):
    console.print(Panel.fit("[bold yellow]⚙️   SECURE PASSWORD GENERATOR[/bold yellow]", border_style="yellow"))

    length  = IntPrompt.ask("  Length",  default=16)
    count   = IntPrompt.ask("  Count",   default=8)
    symbols = Confirm.ask("  Include symbols?", default=True)
    ambig   = Confirm.ask("  Exclude ambiguous chars (0,O,l,1,I)?", default=True)

    charset = string.ascii_letters + string.digits
    if symbols: charset += "!@#$%^&*-_=+?"
    if ambig:   charset = "".join(c for c in charset if c not in "0Ol1I")

    tbl = Table(title="[yellow]Generated Passwords[/yellow]", box=box.ROUNDED, border_style="yellow")
    tbl.add_column("#",        style="bold yellow", justify="center", width=5)
    tbl.add_column("PASSWORD", style="bold white",  width=30)
    tbl.add_column("ENTROPY",  style="bold cyan",   justify="center", width=15)
    tbl.add_column("RATING",   style="bold green",  justify="center", width=12)

    for i in range(1, count + 1):
        pwd     = ''.join(random.choices(charset, k=length))
        entropy = len(pwd) * math.log2(len(charset))
        rating  = "EXCELLENT" if entropy >= 100 else "STRONG" if entropy >= 70 else "GOOD"
        tbl.add_row(str(i), pwd, f"{entropy:.1f} bits", rating)

    console.print("\n"); console.print(tbl)
    console.print(Panel(
        "[bold yellow]💡  Password Management Tips:[/bold yellow]\n"
        "  • Use a password manager (Bitwarden, 1Password, KeePass)\n"
        "  • Never reuse passwords across sites\n"
        "  • Enable 2FA on all important accounts\n"
        "  • Change passwords every 6 months for critical accounts",
        border_style="dim"
    ))
    session.add_result("Password", "Generator", f"{count} passwords", "Done", "")
    input("\n  Press Enter to return...")

# ─── Main Lab Runner ──────────────────────────────────────────────────────────
class PasswordLab:
    def __init__(self, session): self.session = session

    def run(self):
        TOOLS = {
            "1": ("Password Strength Checker", strength_checker),
            "2": ("Hash Identifier",           hash_identifier),
            "3": ("Hash Generator",            hash_generator),
            "4": ("Dictionary Hash Cracker",   hash_cracker),
            "5": ("Secure Password Generator", password_generator),
        }
        while True:
            console.print(Panel.fit("[bold yellow]🔑  PASSWORD SECURITY LAB[/bold yellow]", border_style="yellow"))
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
