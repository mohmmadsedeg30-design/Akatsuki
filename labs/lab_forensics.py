#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Akatsuki — Digital Forensics Lab
Tools: File metadata, Hex dump, Strings extractor, File type detector,
       Log analyzer, Steganography intro, Hash verification
"""

import os
import hashlib
import struct
import subprocess
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt, IntPrompt
from rich import box

console = Console()

FILE_SIGNATURES = {
    b'\xff\xd8\xff':         "JPEG Image",
    b'\x89PNG\r\n\x1a\n':   "PNG Image",
    b'GIF87a':               "GIF Image",
    b'GIF89a':               "GIF Image",
    b'%PDF':                 "PDF Document",
    b'PK\x03\x04':          "ZIP Archive / DOCX / XLSX",
    b'\x1f\x8b':            "GZIP Archive",
    b'BZh':                  "BZIP2 Archive",
    b'\x7fELF':             "ELF Executable (Linux)",
    b'MZ':                   "PE Executable (Windows)",
    b'\xca\xfe\xba\xbe':    "Mach-O Executable (macOS)",
    b'RIFF':                 "WAV / AVI Media",
    b'\x00\x00\x00\x18ftyp': "MP4 Video",
    b'ID3':                  "MP3 Audio",
    b'OggS':                 "OGG Audio",
    b'\x25\x21':            "PostScript",
    b'<!DOCTYPE':            "HTML Document",
    b'<html':               "HTML Document",
    b'<?xml':               "XML Document",
    b'{"':                   "JSON Data",
    b'#!/':                  "Shell Script",
}

def file_metadata(session):
    console.print(Panel.fit("[bold orange1]🔍  FILE METADATA ANALYZER[/bold orange1]", border_style="orange1"))
    path = Prompt.ask("  File path")

    if not os.path.exists(path):
        console.print(f"[red]  [!] File not found: {path}[/red]")
        input("\n  Press Enter to return...")
        return

    stat = os.stat(path)
    import datetime

    tbl = Table(title=f"[orange1]File Metadata — {os.path.basename(path)}[/orange1]",
                box=box.ROUNDED, border_style="orange1")
    tbl.add_column("FIELD",  style="bold yellow", width=22)
    tbl.add_column("VALUE",  style="bold white",  width=55)

    tbl.add_row("Filename",    os.path.basename(path))
    tbl.add_row("Full Path",   os.path.abspath(path))
    tbl.add_row("Size",        f"{stat.st_size:,} bytes ({stat.st_size/1024:.2f} KB)")
    tbl.add_row("Created",     datetime.datetime.fromtimestamp(stat.st_ctime).strftime("%Y-%m-%d %H:%M:%S"))
    tbl.add_row("Modified",    datetime.datetime.fromtimestamp(stat.st_mtime).strftime("%Y-%m-%d %H:%M:%S"))
    tbl.add_row("Accessed",    datetime.datetime.fromtimestamp(stat.st_atime).strftime("%Y-%m-%d %H:%M:%S"))
    tbl.add_row("Permissions", oct(stat.st_mode))
    tbl.add_row("Owner UID",   str(stat.st_uid))

    # File type detection
    try:
        with open(path, 'rb') as f:
            header = f.read(16)
        ftype = "Unknown"
        for sig, name in FILE_SIGNATURES.items():
            if header.startswith(sig):
                ftype = name; break
        tbl.add_row("File Type",  ftype)
    except:
        pass

    # Hashes
    try:
        with open(path, 'rb') as f:
            data = f.read()
        tbl.add_row("MD5",    hashlib.md5(data).hexdigest())
        tbl.add_row("SHA-1",  hashlib.sha1(data).hexdigest())
        tbl.add_row("SHA-256",hashlib.sha256(data).hexdigest())
    except:
        pass

    console.print("\n"); console.print(tbl)
    session.add_result("Forensics", "File Metadata", path, "Done", "")
    input("\n  Press Enter to return...")

def hex_dump(session):
    console.print(Panel.fit("[bold orange1]🔢  HEX DUMP[/bold orange1]", border_style="orange1"))
    path  = Prompt.ask("  File path")
    lines = IntPrompt.ask("  Lines to display (16 bytes each)", default=16)

    if not os.path.exists(path):
        console.print(f"[red]  [!] File not found: {path}[/red]")
        input("\n  Press Enter to return...")
        return

    try:
        with open(path, 'rb') as f:
            data = f.read(lines * 16)

        console.print(f"\n  [dim]Hex dump of {os.path.basename(path)} (first {len(data)} bytes):[/dim]\n")

        tbl = Table(box=box.SIMPLE, show_header=True, border_style="orange1")
        tbl.add_column("OFFSET",  style="bold yellow", width=10)
        tbl.add_column("HEX",     style="bold white",  width=50)
        tbl.add_column("ASCII",   style="bold cyan",   width=20)

        for i in range(0, len(data), 16):
            chunk = data[i:i+16]
            hex_part   = ' '.join(f'{b:02x}' for b in chunk)
            ascii_part = ''.join(chr(b) if 32 <= b < 127 else '.' for b in chunk)
            tbl.add_row(f"0x{i:08x}", hex_part, ascii_part)

        console.print(tbl)
        session.add_result("Forensics", "Hex Dump", path, "Done", "")
    except Exception as e:
        console.print(f"[red]  [!] {e}[/red]")

    input("\n  Press Enter to return...")

def strings_extractor(session):
    console.print(Panel.fit("[bold orange1]📝  STRINGS EXTRACTOR[/bold orange1]", border_style="orange1"))
    path   = Prompt.ask("  File path")
    minlen = IntPrompt.ask("  Minimum string length", default=4)

    if not os.path.exists(path):
        console.print(f"[red]  [!] File not found: {path}[/red]")
        input("\n  Press Enter to return...")
        return

    try:
        with open(path, 'rb') as f:
            data = f.read()

        import re
        pattern = rb'[ -~]{' + str(minlen).encode() + rb',}'
        strings = re.findall(pattern, data)

        console.print(f"\n  [cyan]Found {len(strings)} strings (min length {minlen}):[/cyan]\n")

        # Show interesting strings (URLs, emails, IPs, paths)
        interesting = []
        for s in strings:
            decoded = s.decode('ascii', errors='ignore')
            if any(kw in decoded.lower() for kw in
                   ['http','ftp','password','pass','key','secret','token','api',
                    'admin','login','user','email','@','192.168','10.0.','172.']):
                interesting.append(decoded)

        if interesting:
            console.print(Panel(
                "\n".join(f"  [yellow]{s[:80]}[/yellow]" for s in interesting[:30]),
                title="[orange1]Interesting Strings[/orange1]",
                border_style="orange1"
            ))
        else:
            # Show first 20 strings
            for s in strings[:20]:
                console.print(f"  [white]{s.decode('ascii', errors='ignore')[:80]}[/white]")

        session.add_result("Forensics", "Strings", path, "Done", f"{len(strings)} strings")
    except Exception as e:
        console.print(f"[red]  [!] {e}[/red]")

    input("\n  Press Enter to return...")

def log_analyzer(session):
    console.print(Panel.fit("[bold orange1]📋  LOG ANALYZER[/bold orange1]", border_style="orange1"))
    path = Prompt.ask("  Log file path (or press Enter for demo)", default="")

    import re, datetime

    if not path:
        # Demo with synthetic log
        demo_log = """
192.168.1.100 - - [18/Jun/2024:10:23:01 +0000] "GET /admin HTTP/1.1" 403 287
10.0.0.5 - - [18/Jun/2024:10:23:15 +0000] "POST /login HTTP/1.1" 200 512
192.168.1.100 - - [18/Jun/2024:10:23:16 +0000] "POST /login HTTP/1.1" 401 128
192.168.1.100 - - [18/Jun/2024:10:23:17 +0000] "POST /login HTTP/1.1" 401 128
192.168.1.100 - - [18/Jun/2024:10:23:18 +0000] "POST /login HTTP/1.1" 401 128
192.168.1.100 - - [18/Jun/2024:10:23:19 +0000] "POST /login HTTP/1.1" 401 128
10.0.0.5 - admin [18/Jun/2024:10:24:00 +0000] "GET /dashboard HTTP/1.1" 200 4096
192.168.1.200 - - [18/Jun/2024:10:25:00 +0000] "GET /../../etc/passwd HTTP/1.1" 400 128
10.0.0.99 - - [18/Jun/2024:10:26:00 +0000] "GET /wp-admin HTTP/1.1" 404 128
"""
        lines = demo_log.strip().split('\n')
        console.print("[dim]  Using demo log data...[/dim]")
    else:
        if not os.path.exists(path):
            console.print(f"[red]  [!] File not found.[/red]")
            input("\n  Press Enter to return...")
            return
        with open(path) as f:
            lines = f.readlines()[:500]

    # Analyze
    ip_counts = {}
    status_counts = {}
    suspicious = []

    for line in lines:
        # Extract IP
        ip_match = re.match(r'^(\d+\.\d+\.\d+\.\d+)', line)
        if ip_match:
            ip = ip_match.group(1)
            ip_counts[ip] = ip_counts.get(ip, 0) + 1

        # Extract status code
        status_match = re.search(r'" (\d{3}) ', line)
        if status_match:
            code = status_match.group(1)
            status_counts[code] = status_counts.get(code, 0) + 1

        # Detect suspicious patterns
        for pattern in ['../','etc/passwd','cmd=','exec(','<script','UNION SELECT',
                         '/wp-admin','/phpmyadmin','sqlmap','nikto']:
            if pattern.lower() in line.lower():
                suspicious.append(line.strip()[:100])
                break

    # Top IPs
    tbl = Table(title="[orange1]Top IPs[/orange1]", box=box.SIMPLE, border_style="orange1")
    tbl.add_column("IP",       style="bold yellow", width=18)
    tbl.add_column("REQUESTS", style="bold white",  width=10)
    tbl.add_column("RISK",     style="bold red",    width=10)

    for ip, count in sorted(ip_counts.items(), key=lambda x: -x[1])[:10]:
        risk = "[bold red]HIGH[/bold red]" if count > 10 else "[yellow]MED[/yellow]" if count > 5 else "[green]LOW[/green]"
        tbl.add_row(ip, str(count), risk)

    console.print("\n"); console.print(tbl)

    # Status codes
    tbl2 = Table(title="[orange1]HTTP Status Codes[/orange1]", box=box.SIMPLE, border_style="orange1")
    tbl2.add_column("CODE",  style="bold yellow", width=8)
    tbl2.add_column("COUNT", style="bold white",  width=10)
    tbl2.add_column("MEANING", style="dim",       width=25)

    meanings = {"200":"OK","301":"Redirect","302":"Redirect","400":"Bad Request",
                "401":"Unauthorized","403":"Forbidden","404":"Not Found","500":"Server Error"}
    for code, count in sorted(status_counts.items()):
        tbl2.add_row(code, str(count), meanings.get(code, "?"))
    console.print(tbl2)

    if suspicious:
        console.print(Panel(
            "\n".join(f"  [red]{s}[/red]" for s in suspicious[:10]),
            title="[bold red]⚠ Suspicious Requests[/bold red]",
            border_style="red"
        ))

    session.add_result("Forensics", "Log Analyzer", path or "demo", "Done",
                       f"{len(suspicious)} suspicious")
    input("\n  Press Enter to return...")

class ForensicsLab:
    def __init__(self, session): self.session = session
    def run(self):
        TOOLS = {
            "1": ("File Metadata Analyzer", file_metadata),
            "2": ("Hex Dump",               hex_dump),
            "3": ("Strings Extractor",      strings_extractor),
            "4": ("Log Analyzer",           log_analyzer),
        }
        while True:
            console.print(Panel.fit("[bold orange1]🧪  DIGITAL FORENSICS LAB[/bold orange1]", border_style="orange1"))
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
