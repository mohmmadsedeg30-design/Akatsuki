#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Akatsuki — Phishing Awareness Lab
"""

import re
import requests
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt
from rich import box

console = Console()

PHISHING_QUIZ = [
    {"url": "http://faceb00k.com/login",                "is_phishing": True,  "trick": "Letter 'o' replaced with '0'"},
    {"url": "https://facebook.com/login",               "is_phishing": False, "trick": "Legitimate Facebook URL"},
    {"url": "https://instagram-verify.support.net",     "is_phishing": True,  "trick": "Real domain is support.net, not instagram.com"},
    {"url": "https://paypa1.com/signin",                "is_phishing": True,  "trick": "'l' replaced with '1'"},
    {"url": "https://accounts.google.com/login",        "is_phishing": False, "trick": "Legitimate Google subdomain"},
    {"url": "http://google.com.malicious.xyz/login",    "is_phishing": True,  "trick": "Real domain is malicious.xyz"},
    {"url": "https://arnazon.com/deals",                "is_phishing": True,  "trick": "'m' looks like 'rn' (typosquatting)"},
    {"url": "https://amazon.com/deals",                 "is_phishing": False, "trick": "Legitimate Amazon URL"},
    {"url": "https://secure-paypal-verify.com/confirm", "is_phishing": True,  "trick": "PayPal doesn't use this domain"},
    {"url": "https://github.com/login",                 "is_phishing": False, "trick": "Legitimate GitHub URL"},
]

def phishing_quiz(session):
    console.print(Panel.fit(
        "[bold red]🎣  PHISHING URL QUIZ[/bold red]\n"
        "[dim]Can you spot the phishing URLs? Test your skills.[/dim]",
        border_style="red"
    ))

    score = 0
    for i, q in enumerate(PHISHING_QUIZ, 1):
        console.print(f"\n  [bold cyan]Q{i}/{len(PHISHING_QUIZ)}:[/bold cyan] [white]{q['url']}[/white]")
        ans = Prompt.ask("  Is this phishing?", choices=["yes","no"], default="yes")
        correct = (ans == "yes") == q["is_phishing"]
        if correct:
            score += 1
            console.print(f"  [bold green]✔ Correct![/bold green] {q['trick']}")
        else:
            verdict = "PHISHING" if q["is_phishing"] else "LEGITIMATE"
            console.print(f"  [bold red]✗ Wrong![/bold red] This is {verdict}. {q['trick']}")

    pct = int(score / len(PHISHING_QUIZ) * 100)
    color = "green" if pct >= 80 else "yellow" if pct >= 60 else "red"
    console.print(f"\n  [bold {color}]Score: {score}/{len(PHISHING_QUIZ)} ({pct}%)[/bold {color}]")
    session.add_result("Phishing", "URL Quiz", "Interactive", "Done", f"{pct}%")
    input("\n  Press Enter to return...")

def url_analyzer(session):
    console.print(Panel.fit("[bold red]🔍  URL ANALYZER[/bold red]", border_style="red"))
    url = Prompt.ask("  Enter URL to analyze")

    indicators = []
    safe = []

    if url.startswith("https://"): safe.append("Uses HTTPS (encrypted)")
    else: indicators.append("Does NOT use HTTPS")

    domain = re.sub(r'https?://', '', url).split('/')[0]
    if len(url) > 100: indicators.append(f"Unusually long URL ({len(url)} chars)")
    if domain.count('.') > 3: indicators.append(f"Too many dots in domain ({domain.count('.')})")
    if re.search(r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}', domain):
        indicators.append("IP address used instead of domain name")
    if re.search(r'[0-9]', domain.split('.')[0]):
        indicators.append("Domain contains numbers (possible typosquatting)")
    for word in ['verify','secure','account','update','confirm','login','signin','banking','alert']:
        if word in url.lower():
            indicators.append(f"Suspicious keyword: '{word}'")
            break
    if url.count('-') > 3: indicators.append(f"Many hyphens in URL ({url.count('-')})")
    if '@' in url: indicators.append("@ symbol in URL (hides real destination)")
    if '//' in url[8:]: indicators.append("Double slash after protocol")

    if len(url) <= 100: safe.append("Reasonable URL length")
    if domain.count('.') <= 2: safe.append("Normal domain structure")

    tbl = Table(title="[red]URL Analysis Report[/red]", box=box.ROUNDED, border_style="red")
    tbl.add_column("INDICATOR",  style="white",       width=55)
    tbl.add_column("ASSESSMENT", justify="center",    width=15)

    for ind in indicators: tbl.add_row(ind, "[bold red]⚠ WARNING[/bold red]")
    for s in safe:         tbl.add_row(s,   "[bold green]✔ OK[/bold green]")

    console.print("\n"); console.print(tbl)

    risk = len(indicators)
    if risk == 0:   console.print("[bold green]  [+] No phishing indicators detected.[/bold green]")
    elif risk <= 2: console.print("[bold yellow]  [!] Moderate risk — proceed with caution.[/bold yellow]")
    else:           console.print("[bold red]  [!] HIGH RISK — likely a phishing URL![/bold red]")

    session.add_result("Phishing", "URL Analyzer", url[:40], "Done", f"{risk} indicators")
    input("\n  Press Enter to return...")

def phishing_defense_guide(session):
    console.print(Panel(
        "[bold red]🛡️  PHISHING DEFENSE COMPREHENSIVE GUIDE[/bold red]\n\n"
        "[bold white]How to Identify Phishing Emails:[/bold white]\n"
        "  1. [bold]Urgency & Pressure[/bold] — 'Your account will be closed in 24 hours!'\n"
        "  2. [bold]Suspicious Sender[/bold] — Check full email address, not just display name\n"
        "  3. [bold]Grammar Errors[/bold] — Legitimate companies proofread their emails\n"
        "  4. [bold]Hover Before Click[/bold] — Hover over links to see real destination\n"
        "  5. [bold]Unexpected Attachments[/bold] — Never open .exe, .zip, .doc with macros\n"
        "  6. [bold]Requests for Credentials[/bold] — Legit companies never ask for passwords via email\n\n"
        "[bold white]Technical Defenses:[/bold white]\n"
        "  • Enable SPF, DKIM, DMARC on your email domain\n"
        "  • Use email filtering (Google Workspace, Microsoft Defender)\n"
        "  • Deploy browser extensions: uBlock Origin, PhishTank\n"
        "  • Use DNS filtering: Cloudflare 1.1.1.2 (malware blocking)\n\n"
        "[bold white]If You Clicked a Phishing Link:[/bold white]\n"
        "  1. Disconnect from internet immediately\n"
        "  2. Change passwords from a different device\n"
        "  3. Enable 2FA on all accounts\n"
        "  4. Run antivirus scan\n"
        "  5. Monitor bank accounts for suspicious activity\n"
        "  6. Report to: phishing@irs.gov / reportphishing@apwg.org",
        border_style="red"
    ))
    session.add_result("Phishing", "Defense Guide", "Education", "Done", "")
    input("\n  Press Enter to return...")

class PhishingLab:
    def __init__(self, session): self.session = session
    def run(self):
        TOOLS = {
            "1": ("Phishing URL Quiz",      phishing_quiz),
            "2": ("URL Analyzer",           url_analyzer),
            "3": ("Defense Guide",          phishing_defense_guide),
        }
        while True:
            console.print(Panel.fit("[bold red]🎣  PHISHING AWARENESS LAB[/bold red]", border_style="red"))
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
