#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Akatsuki — OSINT Lab
Tools: WHOIS, DNS Enum, IP Geolocation, Subdomain Enum,
       Email Harvester, Shodan Info, Google Dorks Guide, Metadata
"""

import socket
import requests
import json
import subprocess
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt
from rich import box

console = Console()

# ─── WHOIS Lookup ─────────────────────────────────────────────────────────────
def whois_lookup(session):
    console.print(Panel.fit("[bold cyan]🔍  WHOIS LOOKUP[/bold cyan]", border_style="cyan"))
    domain = Prompt.ask("  Domain or IP", default="example.com")

    try:
        import whois as python_whois
        w = python_whois.whois(domain)
        tbl = Table(title=f"[cyan]WHOIS — {domain}[/cyan]", box=box.ROUNDED, border_style="cyan")
        tbl.add_column("Field",  style="bold yellow", width=25)
        tbl.add_column("Value",  style="bold white",  width=55)

        fields = [
            ("Domain Name",    str(w.domain_name)),
            ("Registrar",      str(w.registrar)),
            ("Creation Date",  str(w.creation_date)),
            ("Expiry Date",    str(w.expiration_date)),
            ("Updated Date",   str(w.updated_date)),
            ("Name Servers",   str(w.name_servers)),
            ("Status",         str(w.status)[:80] if w.status else "N/A"),
            ("Emails",         str(w.emails)),
            ("Registrant Org", str(w.org)),
            ("Country",        str(w.country)),
        ]
        for f, v in fields:
            tbl.add_row(f, (v or "N/A")[:55])

        console.print("\n"); console.print(tbl)
        session.add_result("OSINT", "WHOIS", domain, "Done", str(w.registrar)[:40])
    except Exception as e:
        # Fallback: system whois
        try:
            r = subprocess.run(["whois", domain], capture_output=True, text=True, timeout=15)
            console.print(Panel(r.stdout[:2000], title=f"[cyan]WHOIS — {domain}[/cyan]", border_style="cyan"))
            session.add_result("OSINT", "WHOIS", domain, "Done", "")
        except:
            console.print(f"[red]  [!] {e}[/red]")

    input("\n  Press Enter to return...")

# ─── DNS Enumeration ──────────────────────────────────────────────────────────
def dns_enum(session):
    console.print(Panel.fit("[bold cyan]🌐  DNS ENUMERATION[/bold cyan]", border_style="cyan"))
    domain = Prompt.ask("  Domain", default="example.com")

    record_types = ["A", "AAAA", "MX", "NS", "TXT", "SOA", "CNAME", "PTR", "SRV"]

    tbl = Table(title=f"[cyan]DNS Records — {domain}[/cyan]", box=box.ROUNDED, border_style="cyan")
    tbl.add_column("TYPE",   style="bold yellow", width=8)
    tbl.add_column("RECORD", style="bold white",  width=65)

    try:
        import dns.resolver
        for rtype in record_types:
            try:
                answers = dns.resolver.resolve(domain, rtype, lifetime=5)
                for rdata in answers:
                    tbl.add_row(rtype, str(rdata))
            except:
                tbl.add_row(rtype, "[dim]No record / Error[/dim]")
    except ImportError:
        # Fallback: socket
        try:
            ip = socket.gethostbyname(domain)
            tbl.add_row("A", ip)
            info = socket.getaddrinfo(domain, None)
            for i in set([x[4][0] for x in info]):
                tbl.add_row("A/AAAA", i)
        except Exception as e:
            console.print(f"[red]  [!] {e}[/red]")

    console.print("\n"); console.print(tbl)
    session.add_result("OSINT", "DNS Enum", domain, "Done", "")
    input("\n  Press Enter to return...")

# ─── IP Geolocation ───────────────────────────────────────────────────────────
def ip_geolocation(session):
    console.print(Panel.fit("[bold cyan]🌍  IP GEOLOCATION[/bold cyan]", border_style="cyan"))
    ip = Prompt.ask("  IP Address", default="8.8.8.8")

    try:
        r = requests.get(f"https://ipapi.co/{ip}/json/", timeout=10)
        if r.status_code == 200:
            d = r.json()
            tbl = Table(title=f"[cyan]Geolocation — {ip}[/cyan]", box=box.ROUNDED, border_style="cyan")
            tbl.add_column("Field",  style="bold yellow", width=22)
            tbl.add_column("Value",  style="bold white",  width=45)

            rows = [
                ("IP",           d.get("ip")),
                ("Country",      d.get("country_name")),
                ("Country Code", d.get("country_code")),
                ("Region",       d.get("region")),
                ("City",         d.get("city")),
                ("Postal Code",  d.get("postal")),
                ("Latitude",     str(d.get("latitude"))),
                ("Longitude",    str(d.get("longitude"))),
                ("Timezone",     d.get("timezone")),
                ("ISP / Org",    d.get("org")),
                ("ASN",          d.get("asn")),
                ("Currency",     d.get("currency_name")),
                ("Languages",    d.get("languages")),
            ]
            for f, v in rows:
                tbl.add_row(f, str(v or "N/A"))

            console.print("\n"); console.print(tbl)
            session.add_result("OSINT", "IP Geolocation", ip, "Done",
                               f"{d.get('city','?')}, {d.get('country_name','?')}")
        else:
            console.print(f"[red]  [!] API returned {r.status_code}[/red]")
    except Exception as e:
        console.print(f"[red]  [!] {e}[/red]")

    input("\n  Press Enter to return...")

# ─── Subdomain Enumerator ─────────────────────────────────────────────────────
def subdomain_enum(session):
    console.print(Panel.fit(
        "[bold cyan]🔎  SUBDOMAIN ENUMERATOR[/bold cyan]\n"
        "[dim]Brute-forces common subdomains via DNS resolution.[/dim]",
        border_style="cyan"
    ))
    domain = Prompt.ask("  Domain", default="example.com")

    subdomains = [
        "www","mail","ftp","smtp","pop","imap","webmail","admin","portal",
        "api","dev","staging","test","beta","app","mobile","m","vpn","remote",
        "ns1","ns2","mx","mx1","mx2","blog","shop","store","cdn","static",
        "media","img","images","assets","files","download","docs","help",
        "support","status","monitor","dashboard","panel","cpanel","whm",
        "webdisk","autodiscover","autoconfig","git","gitlab","jenkins","jira",
        "confluence","wiki","kb","forum","community","chat","slack","zoom",
        "meet","video","stream","live","news","press","media","marketing",
    ]

    found = []
    import threading
    _lock = threading.Lock()

    def _resolve(sub):
        try:
            full = f"{sub}.{domain}"
            ip = socket.gethostbyname(full)
            with _lock: found.append((full, ip))
        except:
            pass

    console.print(f"\n  [cyan]Checking {len(subdomains)} subdomains...[/cyan]\n")

    from rich.progress import Progress, SpinnerColumn, BarColumn, TextColumn
    threads = []
    with Progress(SpinnerColumn(), TextColumn("{task.description}"),
                  BarColumn(), TextColumn("{task.percentage:>3.0f}%"), console=console) as prog:
        task = prog.add_task("[cyan]Enumerating...", total=len(subdomains))
        for sub in subdomains:
            t = threading.Thread(target=_resolve, args=(sub,), daemon=True)
            threads.append(t); t.start()
            if len(threads) >= 30:
                for th in threads: th.join()
                threads = []
            prog.advance(task)
        for th in threads: th.join()

    if found:
        tbl = Table(title=f"[cyan]Subdomains Found — {domain}[/cyan]", box=box.ROUNDED, border_style="cyan")
        tbl.add_column("SUBDOMAIN", style="bold yellow", width=40)
        tbl.add_column("IP",        style="bold white",  width=20)
        for sub, ip in sorted(found): tbl.add_row(sub, ip)
        console.print(tbl)
        session.add_result("OSINT", "Subdomain Enum", domain, "Done", f"{len(found)} found")
    else:
        console.print("[yellow]  No subdomains resolved.[/yellow]")

    input("\n  Press Enter to return...")

# ─── Google Dorks Guide ───────────────────────────────────────────────────────
def google_dorks(session):
    console.print(Panel.fit("[bold cyan]🔎  GOOGLE DORKS REFERENCE[/bold cyan]", border_style="cyan"))

    dorks = [
        ("site:",          "site:example.com",                "All pages of a domain"),
        ("filetype:",      "filetype:pdf site:gov",           "Find specific file types"),
        ("intitle:",       "intitle:\"index of\"",            "Directory listings"),
        ("inurl:",         "inurl:admin login",               "URLs containing keywords"),
        ("intext:",        "intext:\"password\" filetype:txt","Text in page body"),
        ("cache:",         "cache:example.com",               "Google cached version"),
        ("link:",          "link:example.com",                "Pages linking to domain"),
        ("related:",       "related:example.com",             "Similar websites"),
        ("\"\"",           "\"default password\"",            "Exact phrase search"),
        ("- (exclude)",    "site:example.com -www",           "Exclude results"),
        ("OR",             "site:gov OR site:edu",            "Multiple sites"),
        ("ext:",           "ext:sql intext:password",         "File extension search"),
        ("inurl:wp-admin", "inurl:wp-admin site:example.com", "WordPress admin panels"),
        ("intitle:webcam", "intitle:\"webcam\" inurl:view",   "Exposed webcams"),
        ("filetype:env",   "filetype:env DB_PASSWORD",        "Exposed .env files"),
    ]

    tbl = Table(title="[cyan]Google Dork Operators[/cyan]", box=box.ROUNDED, border_style="cyan")
    tbl.add_column("OPERATOR",   style="bold yellow", width=18)
    tbl.add_column("EXAMPLE",    style="bold white",  width=38)
    tbl.add_column("PURPOSE",    style="dim",         width=35)

    for op, ex, purpose in dorks:
        tbl.add_row(op, ex, purpose)

    console.print("\n"); console.print(tbl)
    console.print(Panel(
        "[bold yellow]⚠  Legal Notice:[/bold yellow]\n"
        "  Google Dorks are a passive OSINT technique.\n"
        "  Using them to access unauthorized systems is illegal.\n"
        "  Use only for reconnaissance on systems you own or have permission to test.",
        border_style="yellow"
    ))
    session.add_result("OSINT", "Google Dorks", "Reference", "Done", "")
    input("\n  Press Enter to return...")

# ─── Email Header Analyzer ────────────────────────────────────────────────────
def email_header_analyzer(session):
    console.print(Panel.fit("[bold cyan]📧  EMAIL HEADER ANALYZER[/bold cyan]", border_style="cyan"))
    console.print(Panel(
        "[bold white]Paste your email headers below (end with a blank line):[/bold white]\n"
        "[dim]Gmail: Open email → ⋮ → Show original\n"
        "Outlook: File → Properties → Internet headers[/dim]",
        border_style="dim"
    ))

    lines = []
    console.print("[dim]  (Paste headers, then press Enter twice)[/dim]")
    while True:
        try:
            line = input()
            if line == "": break
            lines.append(line)
        except (EOFError, KeyboardInterrupt):
            break

    if not lines:
        console.print("[yellow]  No headers provided.[/yellow]")
        input("\n  Press Enter to return...")
        return

    headers_text = "\n".join(lines)

    import re
    tbl = Table(title="[cyan]Email Header Analysis[/cyan]", box=box.ROUNDED, border_style="cyan")
    tbl.add_column("FIELD",  style="bold yellow", width=22)
    tbl.add_column("VALUE",  style="bold white",  width=60)

    patterns = {
        "From":             r"^From:\s*(.+)$",
        "To":               r"^To:\s*(.+)$",
        "Subject":          r"^Subject:\s*(.+)$",
        "Date":             r"^Date:\s*(.+)$",
        "Reply-To":         r"^Reply-To:\s*(.+)$",
        "X-Originating-IP": r"X-Originating-IP:\s*(.+)$",
        "Received (first)": r"^Received:\s*(.+)$",
        "Message-ID":       r"^Message-ID:\s*(.+)$",
        "DKIM-Signature":   r"^DKIM-Signature:\s*(.+)$",
        "SPF Result":       r"spf=(\w+)",
        "DMARC Result":     r"dmarc=(\w+)",
    }

    for field, pattern in patterns.items():
        match = re.search(pattern, headers_text, re.MULTILINE | re.IGNORECASE)
        if match:
            tbl.add_row(field, match.group(1)[:60])

    # Extract all IPs
    ips = re.findall(r'\b(?:\d{1,3}\.){3}\d{1,3}\b', headers_text)
    if ips:
        tbl.add_row("IPs Found", ", ".join(set(ips[:5])))

    console.print("\n"); console.print(tbl)
    session.add_result("OSINT", "Email Header Analyzer", "Pasted headers", "Done", "")
    input("\n  Press Enter to return...")

# ─── Main Lab Runner ──────────────────────────────────────────────────────────
class OsintLab:
    def __init__(self, session): self.session = session

    def run(self):
        TOOLS = {
            "1": ("WHOIS Lookup",          whois_lookup),
            "2": ("DNS Enumeration",        dns_enum),
            "3": ("IP Geolocation",         ip_geolocation),
            "4": ("Subdomain Enumerator",   subdomain_enum),
            "5": ("Google Dorks Reference", google_dorks),
            "6": ("Email Header Analyzer",  email_header_analyzer),
        }
        while True:
            console.print(Panel.fit("[bold cyan]🔍  OSINT LAB[/bold cyan]", border_style="cyan"))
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
