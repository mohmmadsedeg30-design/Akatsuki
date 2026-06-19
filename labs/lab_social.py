#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Akatsuki — Social Media Security Lab
Tools: Account security audit, 2FA guide, breach check,
       profile OSINT, privacy settings guide, attack vectors
"""

import requests
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt, Confirm
from rich import box

console = Console()

# ─── Account Security Audit ───────────────────────────────────────────────────
def account_audit(session):
    console.print(Panel.fit(
        "[bold magenta]🔐  SOCIAL MEDIA ACCOUNT SECURITY AUDIT[/bold magenta]\n"
        "[dim]Interactive checklist to evaluate your account security.[/dim]",
        border_style="magenta"
    ))

    platform = Prompt.ask("  Platform", choices=["facebook","instagram","twitter","linkedin","tiktok"], default="facebook")

    checklist = [
        ("Is 2FA (Two-Factor Authentication) enabled?",         True,  "CRITICAL"),
        ("Is your password unique (not reused elsewhere)?",     True,  "CRITICAL"),
        ("Is your password 12+ characters long?",               True,  "HIGH"),
        ("Have you reviewed connected third-party apps?",       False, "HIGH"),
        ("Are login alerts/notifications enabled?",             False, "HIGH"),
        ("Is your email account also secured with 2FA?",        True,  "CRITICAL"),
        ("Have you reviewed active sessions recently?",         False, "MEDIUM"),
        ("Is your profile set to private (if desired)?",        False, "MEDIUM"),
        ("Do you avoid clicking links in DMs from strangers?",  True,  "HIGH"),
        ("Have you checked for account breaches (HaveIBeenPwned)?", False, "MEDIUM"),
        ("Do you use a password manager?",                      False, "HIGH"),
        ("Is your recovery phone/email up to date?",            False, "MEDIUM"),
    ]

    score = 0
    answers = []
    for question, _, severity in checklist:
        ans = Confirm.ask(f"  [{severity}] {question}")
        if ans: score += 1
        answers.append((question, ans, severity))

    tbl = Table(title=f"[magenta]Security Audit — {platform.capitalize()}[/magenta]",
                box=box.ROUNDED, border_style="magenta")
    tbl.add_column("CHECK",    style="white",       width=52)
    tbl.add_column("SEVERITY", style="bold yellow", width=10)
    tbl.add_column("STATUS",   justify="center",    width=12)

    for question, ans, severity in answers:
        sev_color = "red" if severity == "CRITICAL" else "yellow" if severity == "HIGH" else "white"
        status = "[bold green]✔ YES[/bold green]" if ans else "[bold red]✗ NO[/bold red]"
        tbl.add_row(question[:52], f"[{sev_color}]{severity}[/{sev_color}]", status)

    console.print("\n"); console.print(tbl)

    pct = int(score / len(checklist) * 100)
    color = "green" if pct >= 80 else "yellow" if pct >= 50 else "red"
    rating = "SECURE" if pct >= 80 else "MODERATE" if pct >= 50 else "AT RISK"
    console.print(f"\n  [bold {color}]Security Rating: {pct}% — {rating}[/bold {color}]")

    if pct < 80:
        console.print("\n  [bold yellow]  Recommendations:[/bold yellow]")
        for question, ans, severity in answers:
            if not ans and severity in ["CRITICAL", "HIGH"]:
                console.print(f"  [red]  → Fix:[/red] {question}")

    session.add_result("Social", "Account Audit", platform, "Done", f"{pct}% — {rating}")
    input("\n  Press Enter to return...")

# ─── Attack Vectors Education ─────────────────────────────────────────────────
def attack_vectors(session):
    console.print(Panel.fit("[bold magenta]⚔️   SOCIAL MEDIA ATTACK VECTORS[/bold magenta]", border_style="magenta"))

    attacks = [
        ("Phishing Pages",
         "Fake login pages mimicking Facebook/Instagram to steal credentials.",
         "Always verify URL. Use bookmarks. Enable 2FA.",
         "CRITICAL"),
        ("Credential Stuffing",
         "Using leaked username/password combos from other breaches to try on social accounts.",
         "Use unique passwords. Check HaveIBeenPwned.com.",
         "HIGH"),
        ("SIM Swapping",
         "Attacker convinces carrier to transfer your phone number to steal SMS 2FA codes.",
         "Use authenticator app (not SMS) for 2FA. Add carrier PIN.",
         "HIGH"),
        ("Social Engineering",
         "Manipulating victims via fake support calls, DMs, or impersonation.",
         "Never share OTP codes. Verify via official channels.",
         "CRITICAL"),
        ("Session Hijacking",
         "Stealing browser cookies to access accounts without password.",
         "Log out from public devices. Use HTTPS. Enable login alerts.",
         "HIGH"),
        ("OAuth Token Abuse",
         "Malicious apps request excessive permissions via OAuth.",
         "Review and revoke suspicious connected apps regularly.",
         "MEDIUM"),
        ("Brute Force",
         "Automated guessing of passwords, often rate-limited by platforms.",
         "Strong unique password + 2FA blocks this completely.",
         "MEDIUM"),
        ("Account Takeover via Email",
         "Compromising the linked email account to reset social media password.",
         "Secure your email first — it's the master key.",
         "CRITICAL"),
        ("Fake Friend Requests",
         "Cloned profiles used to gather info or spread malware.",
         "Verify identities. Keep profile private. Limit friend list visibility.",
         "MEDIUM"),
        ("Malicious Links in DMs",
         "Shortened URLs leading to phishing sites or malware downloads.",
         "Don't click links from unknown senders. Use URL expanders.",
         "HIGH"),
    ]

    tbl = Table(title="[magenta]Social Media Attack Vectors[/magenta]",
                box=box.ROUNDED, border_style="magenta")
    tbl.add_column("ATTACK",      style="bold red",    width=22)
    tbl.add_column("HOW IT WORKS",style="white",       width=38)
    tbl.add_column("DEFENSE",     style="bold green",  width=35)
    tbl.add_column("RISK",        style="bold yellow", width=10)

    for name, how, defense, risk in attacks:
        risk_color = "red" if risk == "CRITICAL" else "yellow" if risk == "HIGH" else "white"
        tbl.add_row(name, how, defense, f"[{risk_color}]{risk}[/{risk_color}]")

    console.print("\n"); console.print(tbl)
    session.add_result("Social", "Attack Vectors", "Education", "Done", "")
    input("\n  Press Enter to return...")

# ─── 2FA Setup Guide ─────────────────────────────────────────────────────────
def twofa_guide(session):
    console.print(Panel.fit("[bold magenta]🔑  TWO-FACTOR AUTHENTICATION GUIDE[/bold magenta]", border_style="magenta"))

    platforms = {
        "Facebook":  "Settings → Security and Login → Two-Factor Authentication → Use Authentication App",
        "Instagram": "Settings → Security → Two-Factor Authentication → Authentication App",
        "Twitter/X": "Settings → Security → Two-factor authentication → Authentication app",
        "LinkedIn":  "Settings → Sign in & security → Two-step verification",
        "TikTok":    "Profile → ⋮ → Security → 2-step verification",
        "Google":    "myaccount.google.com → Security → 2-Step Verification",
        "GitHub":    "Settings → Password and authentication → Enable 2FA",
    }

    tbl = Table(title="[magenta]2FA Setup Instructions[/magenta]", box=box.ROUNDED, border_style="magenta")
    tbl.add_column("PLATFORM", style="bold yellow", width=15)
    tbl.add_column("PATH",     style="bold white",  width=65)

    for platform, path in platforms.items():
        tbl.add_row(platform, path)

    console.print("\n"); console.print(tbl)

    console.print(Panel(
        "[bold white]Recommended Authenticator Apps:[/bold white]\n"
        "  🥇 [bold green]Google Authenticator[/bold green] — Simple, widely supported\n"
        "  🥈 [bold green]Authy[/bold green]               — Cloud backup, multi-device\n"
        "  🥉 [bold green]Microsoft Authenticator[/bold green] — Works with MS accounts\n"
        "  🔒 [bold green]Aegis (Android)[/bold green]    — Open source, encrypted backup\n"
        "  🔒 [bold green]Raivo (iOS)[/bold green]        — Open source for iPhone\n\n"
        "[bold yellow]⚠  Avoid SMS 2FA when possible — SIM swapping is a real threat.[/bold yellow]",
        border_style="green"
    ))
    session.add_result("Social", "2FA Guide", "Education", "Done", "")
    input("\n  Press Enter to return...")

# ─── HaveIBeenPwned Check ─────────────────────────────────────────────────────
def breach_check(session):
    console.print(Panel.fit(
        "[bold magenta]💀  BREACH CHECK — Have I Been Pwned[/bold magenta]\n"
        "[dim]Check if an email has appeared in known data breaches.[/dim]",
        border_style="magenta"
    ))

    email = Prompt.ask("  Email address to check")

    try:
        # Using the public API (no key needed for email check via website)
        import hashlib
        # k-anonymity password check
        console.print(f"\n  [cyan]Checking {email} against breach databases...[/cyan]")

        r = requests.get(
            f"https://haveibeenpwned.com/api/v3/breachedaccount/{email}",
            headers={"User-Agent": "Akatsuki-EthicalHackLab"},
            timeout=10
        )

        if r.status_code == 200:
            breaches = r.json()
            console.print(f"\n[bold red]  [!] BREACHED! Found in {len(breaches)} breach(es):[/bold red]")
            tbl = Table(box=box.SIMPLE, border_style="red")
            tbl.add_column("BREACH",  style="bold red",   width=25)
            tbl.add_column("DATE",    style="white",       width=12)
            tbl.add_column("PWNED",   style="bold yellow", width=12)
            tbl.add_column("DATA",    style="dim",         width=40)
            for b in breaches[:10]:
                tbl.add_row(
                    b.get("Name", "?"),
                    b.get("BreachDate", "?"),
                    f"{b.get('PwnCount', 0):,}",
                    ", ".join(b.get("DataClasses", [])[:4])
                )
            console.print(tbl)
            console.print("\n  [bold yellow]  Action:[/bold yellow] Change your password immediately and enable 2FA.")
            session.add_result("Social", "Breach Check", email, "BREACHED", f"{len(breaches)} breaches")
        elif r.status_code == 404:
            console.print(f"\n[bold green]  [+] Good news! {email} was NOT found in known breaches.[/bold green]")
            session.add_result("Social", "Breach Check", email, "Clean", "")
        elif r.status_code == 429:
            console.print("[yellow]  [!] Rate limited. Try again in a moment.[/yellow]")
        else:
            console.print(f"[yellow]  [!] API status: {r.status_code}. Visit haveibeenpwned.com manually.[/yellow]")
    except Exception as e:
        console.print(f"[red]  [!] {e}[/red]")
        console.print("  [dim]Visit https://haveibeenpwned.com manually to check.[/dim]")

    input("\n  Press Enter to return...")

# ─── Main Lab Runner ──────────────────────────────────────────────────────────
class SocialLab:
    def __init__(self, session): self.session = session

    def run(self):
        TOOLS = {
            "1": ("Account Security Audit",   account_audit),
            "2": ("Attack Vectors Education", attack_vectors),
            "3": ("2FA Setup Guide",          twofa_guide),
            "4": ("Breach Check (HIBP)",      breach_check),
        }
        while True:
            console.print(Panel.fit("[bold magenta]📱  SOCIAL MEDIA SECURITY LAB[/bold magenta]", border_style="magenta"))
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
