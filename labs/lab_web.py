#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Akatsuki — Web Application Security Lab
Tools: SQLi detector, XSS scanner, Header analyzer, Dir brute-forcer,
       CORS checker, SSL/TLS checker, HTTP method tester, LFI/RFI demo
"""

import requests
import urllib.parse
import ssl
import socket
import concurrent.futures
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt
from rich.progress import Progress, SpinnerColumn, BarColumn, TextColumn
from rich import box

console = Console()
requests.packages.urllib3.disable_warnings()

SECURITY_HEADERS = [
    ("Content-Security-Policy",       "Prevents XSS and injection attacks"),
    ("X-Frame-Options",               "Prevents clickjacking"),
    ("X-Content-Type-Options",        "Prevents MIME sniffing"),
    ("Strict-Transport-Security",     "Enforces HTTPS"),
    ("Referrer-Policy",               "Controls referrer info"),
    ("Permissions-Policy",            "Controls browser features"),
    ("X-XSS-Protection",              "Legacy XSS filter"),
    ("Cache-Control",                 "Controls caching behavior"),
    ("Access-Control-Allow-Origin",   "CORS policy"),
]

SQL_PAYLOADS = [
    ("'", "Basic quote"),
    ("' OR '1'='1", "Auth bypass"),
    ("' OR 1=1--", "Comment bypass"),
    ("1; DROP TABLE users--", "Stacked query"),
    ("' UNION SELECT NULL--", "UNION probe"),
    ("admin'--", "Login bypass"),
    ("' AND SLEEP(3)--", "Time-based blind"),
    ("1' AND '1'='1", "Boolean blind"),
]

XSS_PAYLOADS = [
    ("<script>alert(1)</script>",       "Basic script"),
    ("<img src=x onerror=alert(1)>",    "Img onerror"),
    ("<svg onload=alert(1)>",           "SVG onload"),
    ("javascript:alert(1)",             "JS protocol"),
    ("'><script>alert(1)</script>",     "Attribute break"),
    ("<body onload=alert(1)>",          "Body event"),
]

WORDLIST = [
    "admin", "login", "dashboard", "wp-admin", "phpmyadmin",
    "config", "backup", "test", "dev", "api", "v1", "v2",
    "upload", "uploads", "files", "static", "assets", "images",
    "robots.txt", ".env", ".git", "sitemap.xml", "readme.txt",
    "admin.php", "login.php", "index.php", "config.php",
    "wp-config.php", "database.sql", "db.sql", "dump.sql",
    "console", "manager", "panel", "portal", "secret",
]

# ─── Security Headers Analyzer ───────────────────────────────────────────────
def header_analyzer(session):
    console.print(Panel.fit("[bold blue]🔍  SECURITY HEADERS ANALYZER[/bold blue]", border_style="blue"))
    url = Prompt.ask("  Target URL", default="https://example.com")
    if not url.startswith("http"): url = "https://" + url

    try:
        r = requests.get(url, timeout=10, verify=False, allow_redirects=True)
        headers = r.headers

        tbl = Table(title=f"[blue]Security Headers — {url}[/blue]", box=box.ROUNDED, border_style="blue")
        tbl.add_column("HEADER",       style="bold white",  width=35)
        tbl.add_column("STATUS",       justify="center",    width=12)
        tbl.add_column("VALUE",        style="dim",         width=35)
        tbl.add_column("DESCRIPTION",  style="dim",         width=35)

        found = 0
        for hdr, desc in SECURITY_HEADERS:
            if hdr in headers:
                tbl.add_row(hdr, "[bold green]✔ PRESENT[/bold green]", headers[hdr][:35], desc)
                found += 1
            else:
                tbl.add_row(hdr, "[bold red]✗ MISSING[/bold red]", "-", desc)

        console.print("\n"); console.print(tbl)
        score = int(found / len(SECURITY_HEADERS) * 100)
        color = "green" if score >= 70 else "yellow" if score >= 40 else "red"
        console.print(f"\n  [bold {color}]Security Score: {score}% ({found}/{len(SECURITY_HEADERS)} headers present)[/bold {color}]")
        console.print(f"  [dim]Status Code: {r.status_code} | Server: {headers.get('Server','?')} | X-Powered-By: {headers.get('X-Powered-By','?')}[/dim]")
        session.add_result("Web", "Header Analyzer", url, "Done", f"Score: {score}%")
    except Exception as e:
        console.print(f"[red]  [!] {e}[/red]")

    input("\n  Press Enter to return...")

# ─── SQL Injection Detector ───────────────────────────────────────────────────
def sqli_detector(session):
    console.print(Panel.fit(
        "[bold blue]💉  SQL INJECTION DETECTOR[/bold blue]\n"
        "[dim]Tests URL parameters for SQLi vulnerabilities.[/dim]",
        border_style="blue"
    ))
    console.print("[bold yellow]  ⚠  Use ONLY on systems you own or have written permission to test.[/bold yellow]\n")

    url = Prompt.ask("  Target URL (with parameter)", default="http://testphp.vulnweb.com/artists.php?artist=1")

    findings = []
    try:
        base_r = requests.get(url, timeout=8, verify=False)
        base_len = len(base_r.text)
        base_code = base_r.status_code

        tbl = Table(title="[blue]SQLi Test Results[/blue]", box=box.ROUNDED, border_style="blue")
        tbl.add_column("PAYLOAD",   style="bold yellow", width=30)
        tbl.add_column("TYPE",      style="white",       width=18)
        tbl.add_column("STATUS",    justify="center",    width=10)
        tbl.add_column("INDICATOR", style="dim",         width=30)

        for payload, ptype in SQL_PAYLOADS:
            try:
                test_url = url + urllib.parse.quote(payload)
                r = requests.get(test_url, timeout=6, verify=False)
                diff = abs(len(r.text) - base_len)

                errors = ["sql syntax", "mysql_fetch", "ORA-", "syntax error",
                          "unclosed quotation", "SQLSTATE", "pg_query", "sqlite"]
                error_found = any(e.lower() in r.text.lower() for e in errors)

                if error_found:
                    indicator = "[bold red]SQL ERROR DETECTED[/bold red]"
                    findings.append(payload)
                elif diff > 200:
                    indicator = f"[yellow]Response diff: +{diff} bytes[/yellow]"
                    findings.append(payload)
                else:
                    indicator = "[dim]No obvious change[/dim]"

                tbl.add_row(payload[:30], ptype, str(r.status_code), indicator)
            except:
                tbl.add_row(payload[:30], ptype, "ERR", "[dim]Timeout[/dim]")

        console.print(tbl)

        if findings:
            console.print(f"\n[bold red]  [!] Potential SQLi vulnerability detected! {len(findings)} payload(s) triggered.[/bold red]")
        else:
            console.print("\n[bold green]  [+] No obvious SQLi indicators found.[/bold green]")

        session.add_result("Web", "SQLi Detector", url, "Done",
                           f"{len(findings)} potential findings")
    except Exception as e:
        console.print(f"[red]  [!] {e}[/red]")

    input("\n  Press Enter to return...")

# ─── XSS Scanner ─────────────────────────────────────────────────────────────
def xss_scanner(session):
    console.print(Panel.fit(
        "[bold blue]⚡  XSS SCANNER[/bold blue]\n"
        "[dim]Tests for reflected XSS vulnerabilities in URL parameters.[/dim]",
        border_style="blue"
    ))
    console.print("[bold yellow]  ⚠  Authorized targets only.[/bold yellow]\n")

    url = Prompt.ask("  Target URL (with parameter)", default="http://testphp.vulnweb.com/search.php?test=")

    tbl = Table(title="[blue]XSS Test Results[/blue]", box=box.ROUNDED, border_style="blue")
    tbl.add_column("PAYLOAD",   style="bold yellow", width=35)
    tbl.add_column("TYPE",      style="white",       width=18)
    tbl.add_column("REFLECTED", justify="center",    width=12)

    found = []
    for payload, ptype in XSS_PAYLOADS:
        try:
            test_url = url + urllib.parse.quote(payload)
            r = requests.get(test_url, timeout=6, verify=False)
            reflected = payload in r.text or urllib.parse.unquote(payload) in r.text
            status = "[bold red]✔ REFLECTED[/bold red]" if reflected else "[dim]Not reflected[/dim]"
            if reflected: found.append(payload)
            tbl.add_row(payload[:35], ptype, status)
        except:
            tbl.add_row(payload[:35], ptype, "[dim]Error[/dim]")

    console.print(tbl)
    if found:
        console.print(f"\n[bold red]  [!] {len(found)} payload(s) reflected — potential XSS![/bold red]")
    else:
        console.print("\n[bold green]  [+] No reflected payloads detected.[/bold green]")

    session.add_result("Web", "XSS Scanner", url, "Done", f"{len(found)} reflected")
    input("\n  Press Enter to return...")

# ─── Directory Brute-Forcer ───────────────────────────────────────────────────
def dir_bruteforce(session):
    console.print(Panel.fit(
        "[bold blue]📂  DIRECTORY BRUTE-FORCER[/bold blue]\n"
        "[dim]Discovers hidden files and directories.[/dim]",
        border_style="blue"
    ))
    console.print("[bold yellow]  ⚠  Authorized targets only.[/bold yellow]\n")

    url = Prompt.ask("  Base URL", default="http://testphp.vulnweb.com")
    if url.endswith("/"): url = url[:-1]

    found_dirs = []

    def _check(path):
        try:
            r = requests.get(f"{url}/{path}", timeout=5, verify=False, allow_redirects=False)
            if r.status_code in [200, 301, 302, 403]:
                with _lock_dir:
                    found_dirs.append((path, r.status_code, len(r.content)))
        except:
            pass

    import threading
    _lock_dir = threading.Lock()

    console.print(f"\n  [cyan]Scanning {len(WORDLIST)} paths on {url}...[/cyan]\n")

    with concurrent.futures.ThreadPoolExecutor(max_workers=20) as ex:
        with Progress(SpinnerColumn(), TextColumn("{task.description}"),
                      BarColumn(), TextColumn("{task.percentage:>3.0f}%"), console=console) as prog:
            task = prog.add_task("[blue]Scanning...", total=len(WORDLIST))
            futures = {ex.submit(_check, p): p for p in WORDLIST}
            for f in concurrent.futures.as_completed(futures):
                prog.advance(task)

    if found_dirs:
        tbl = Table(title="[blue]Discovered Paths[/blue]", box=box.ROUNDED, border_style="blue")
        tbl.add_column("PATH",   style="bold yellow", width=30)
        tbl.add_column("CODE",   style="bold white",  justify="center", width=8)
        tbl.add_column("SIZE",   style="dim",         justify="center", width=10)
        tbl.add_column("NOTE",   style="dim",         width=20)

        for path, code, size in sorted(found_dirs, key=lambda x: x[1]):
            note = "OK" if code == 200 else "Redirect" if code in [301,302] else "Forbidden"
            color = "green" if code == 200 else "yellow" if code in [301,302] else "red"
            tbl.add_row(f"/{path}", f"[bold {color}]{code}[/bold {color}]", f"{size}B", note)

        console.print(tbl)
        session.add_result("Web", "Dir Bruteforce", url, "Done", f"{len(found_dirs)} found")
    else:
        console.print("[yellow]  Nothing found.[/yellow]")

    input("\n  Press Enter to return...")

# ─── SSL/TLS Checker ─────────────────────────────────────────────────────────
def ssl_checker(session):
    console.print(Panel.fit("[bold blue]🔒  SSL/TLS CERTIFICATE CHECKER[/bold blue]", border_style="blue"))
    host = Prompt.ask("  Hostname", default="google.com")
    port = 443

    try:
        ctx = ssl.create_default_context()
        with ctx.wrap_socket(socket.socket(), server_hostname=host) as s:
            s.settimeout(8)
            s.connect((host, port))
            cert = s.getpeercert()
            cipher = s.cipher()
            version = s.version()

        import datetime
        expire_str = cert.get("notAfter", "Unknown")
        try:
            expire_dt = datetime.datetime.strptime(expire_str, "%b %d %H:%M:%S %Y %Z")
            days_left = (expire_dt - datetime.datetime.utcnow()).days
            expire_info = f"{expire_str} ({days_left} days left)"
            expire_color = "green" if days_left > 30 else "red"
        except:
            expire_info = expire_str
            expire_color = "white"

        tbl = Table(title=f"[blue]SSL/TLS Info — {host}[/blue]", box=box.ROUNDED, border_style="blue")
        tbl.add_column("Field",  style="bold yellow", width=25)
        tbl.add_column("Value",  style="bold white",  width=55)

        subject = dict(x[0] for x in cert.get("subject", []))
        issuer  = dict(x[0] for x in cert.get("issuer",  []))

        tbl.add_row("Subject CN",     subject.get("commonName", "?"))
        tbl.add_row("Issuer",         issuer.get("organizationName", "?"))
        tbl.add_row("Valid From",     cert.get("notBefore", "?"))
        tbl.add_row("Valid Until",    f"[{expire_color}]{expire_info}[/{expire_color}]")
        tbl.add_row("TLS Version",    version)
        tbl.add_row("Cipher Suite",   cipher[0] if cipher else "?")
        tbl.add_row("Bits",           str(cipher[2]) if cipher else "?")

        sans = cert.get("subjectAltName", [])
        if sans:
            tbl.add_row("SANs", ", ".join(v for _, v in sans[:5]))

        console.print("\n"); console.print(tbl)
        session.add_result("Web", "SSL Checker", host, "Done", f"TLS: {version}")
    except Exception as e:
        console.print(f"[red]  [!] {e}[/red]")

    input("\n  Press Enter to return...")

# ─── CORS Checker ────────────────────────────────────────────────────────────
def cors_checker(session):
    console.print(Panel.fit("[bold blue]🌍  CORS MISCONFIGURATION CHECKER[/bold blue]", border_style="blue"))
    url = Prompt.ask("  Target URL", default="https://example.com")

    origins = [
        "https://evil.com",
        "null",
        "https://attacker.com",
        "http://localhost",
    ]

    tbl = Table(title="[blue]CORS Test Results[/blue]", box=box.ROUNDED, border_style="blue")
    tbl.add_column("ORIGIN",  style="bold yellow", width=30)
    tbl.add_column("ACAO",    style="bold white",  width=30)
    tbl.add_column("RISK",    justify="center",    width=15)

    for origin in origins:
        try:
            r = requests.options(url, headers={"Origin": origin}, timeout=6, verify=False)
            acao = r.headers.get("Access-Control-Allow-Origin", "Not set")
            acac = r.headers.get("Access-Control-Allow-Credentials", "false")
            if acao == origin or acao == "*":
                risk = "[bold red]HIGH[/bold red]" if acac == "true" else "[yellow]MEDIUM[/yellow]"
            else:
                risk = "[green]LOW[/green]"
            tbl.add_row(origin, acao, risk)
        except:
            tbl.add_row(origin, "[dim]Error[/dim]", "[dim]-[/dim]")

    console.print("\n"); console.print(tbl)
    session.add_result("Web", "CORS Checker", url, "Done", "")
    input("\n  Press Enter to return...")

# ─── Main Lab Runner ──────────────────────────────────────────────────────────
class WebLab:
    def __init__(self, session): self.session = session

    def run(self):
        TOOLS = {
            "1": ("Security Headers Analyzer", header_analyzer),
            "2": ("SQL Injection Detector",    sqli_detector),
            "3": ("XSS Scanner",               xss_scanner),
            "4": ("Directory Brute-Forcer",    dir_bruteforce),
            "5": ("SSL/TLS Certificate Check", ssl_checker),
            "6": ("CORS Misconfiguration",     cors_checker),
        }
        while True:
            console.print(Panel.fit("[bold blue]🕸️   WEB APPLICATION SECURITY LAB[/bold blue]", border_style="blue"))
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
