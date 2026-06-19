#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Akatsuki — Main Menu
"""

from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box

console = Console()

MENU_ITEMS = [
    ("1",  "🌐  Network Labs",          "Port scan, ping, traceroute, ARP, banner grab, MITM demo"),
    ("2",  "🕸️   Web Application Labs",  "SQLi, XSS, LFI, CSRF, headers, dir brute-force, JWT"),
    ("3",  "🔑  Password Labs",          "Strength check, entropy, hash cracker, wordlist gen, Hydra sim"),
    ("4",  "🔍  OSINT Labs",             "WHOIS, DNS enum, IP geo, Shodan, email harvest, subdomain enum"),
    ("5",  "📱  Social Media Labs",      "Facebook/Instagram security, account audit, 2FA guide"),
    ("6",  "🎣  Phishing Labs",          "URL analyzer, phishing quiz, email header analysis, kit demo"),
    ("7",  "🔒  Cryptography Labs",      "Encrypt/decrypt, hash, steganography, SSL/TLS analysis"),
    ("8",  "🧪  Forensics Labs",         "File metadata, hex dump, strings extract, log analysis"),
    ("─",  "─────────────────────────", "─────────────────────────────────────────────────────────"),
    ("9",  "📚  Tools Database",         "Browse 100+ ethical hacking tools with descriptions"),
    ("10", "📊  Generate Report",        "Export session results to file"),
    ("11", "🏆  Ethical Certificate",    "Issue your ethical hacking certificate"),
    ("0",  "🚪  Exit",                   "Quit Akatsuki"),
]

def show_main_menu():
    table = Table(
        title="[bold red]⚡  AKATSUKI — MAIN MENU[/bold red]",
        box=box.DOUBLE_EDGE,
        border_style="red",
        header_style="bold magenta",
        show_header=True,
        min_width=80
    )
    table.add_column("OPT", style="bold yellow", justify="center", width=5)
    table.add_column("MODULE", style="bold white", width=28)
    table.add_column("DESCRIPTION", style="dim", width=55)

    for item in MENU_ITEMS:
        table.add_row(*item)

    console.print("\n")
    console.print(table)
