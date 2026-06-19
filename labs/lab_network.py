#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Akatsuki — Network Security Lab
Real tools: Port Scanner, Banner Grabber, Ping, Traceroute,
            DNS Enum, ARP Scan, Service Detection, Firewall Detection
"""

import socket
import threading
import subprocess
import platform
import struct
import time
import ipaddress
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt, IntPrompt
from rich.progress import Progress, SpinnerColumn, BarColumn, TextColumn, TimeElapsedColumn
from rich import box

console = Console()

# ─── Common service ports ────────────────────────────────────────────────────
COMMON_PORTS = {
    21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP", 53: "DNS",
    80: "HTTP", 110: "POP3", 143: "IMAP", 443: "HTTPS", 445: "SMB",
    3306: "MySQL", 3389: "RDP", 5432: "PostgreSQL", 6379: "Redis",
    8080: "HTTP-Alt", 8443: "HTTPS-Alt", 27017: "MongoDB",
    1433: "MSSQL", 5900: "VNC", 6667: "IRC", 9200: "Elasticsearch",
}

open_ports_result = []
_lock = threading.Lock()

# ─── Port Scanner ─────────────────────────────────────────────────────────────
def _scan_port(host, port, timeout=0.7):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(timeout)
        if s.connect_ex((host, port)) == 0:
            banner = ""
            try:
                s.send(b"HEAD / HTTP/1.0\r\n\r\n")
                banner = s.recv(256).decode(errors="ignore").split("\n")[0].strip()
            except:
                pass
            service = COMMON_PORTS.get(port, "unknown")
            with _lock:
                open_ports_result.append((port, service, banner))
        s.close()
    except:
        pass

def port_scanner(session):
    console.print(Panel.fit(
        "[bold green]🔍  PORT SCANNER[/bold green]\n"
        "[dim]Scan open TCP ports on a target host.[/dim]",
        border_style="green"
    ))
    console.print("[bold yellow]  ⚠  Only scan systems you own or have explicit permission to test.[/bold yellow]\n")

    host    = Prompt.ask("  Target IP / Hostname", default="127.0.0.1")
    mode    = Prompt.ask("  Scan mode", choices=["quick","full","custom"], default="quick")

    if mode == "quick":
        ports = list(COMMON_PORTS.keys())
    elif mode == "full":
        ports = list(range(1, 1025))
    else:
        s = IntPrompt.ask("  Start port", default=1)
        e = IntPrompt.ask("  End port",   default=1024)
        ports = list(range(s, e + 1))

    threads_count = IntPrompt.ask("  Threads", default=100)

    open_ports_result.clear()

    try:
        ip = socket.gethostbyname(host)
        console.print(f"\n  [cyan]Resolved:[/cyan] {host} → {ip}")
    except:
        console.print(f"[red]  [!] Cannot resolve {host}[/red]")
        return

    console.print(f"  [cyan]Scanning {len(ports)} ports on {ip}...[/cyan]\n")

    threads = []
    with Progress(SpinnerColumn(), TextColumn("{task.description}"),
                  BarColumn(), TextColumn("{task.percentage:>3.0f}%"),
                  TimeElapsedColumn(), console=console) as prog:
        task = prog.add_task("[green]Scanning...", total=len(ports))
        for port in ports:
            t = threading.Thread(target=_scan_port, args=(ip, port), daemon=True)
            threads.append(t)
            t.start()
            if len(threads) >= threads_count:
                for th in threads: th.join()
                threads = []
            prog.advance(task)
        for th in threads: th.join()

    if open_ports_result:
        tbl = Table(title=f"[green]Open Ports on {ip}[/green]", box=box.ROUNDED, border_style="green")
        tbl.add_column("PORT",    style="bold yellow", justify="center", width=8)
        tbl.add_column("SERVICE", style="bold white",  width=15)
        tbl.add_column("STATE",   style="bold green",  justify="center", width=10)
        tbl.add_column("BANNER",  style="dim",         width=45)
        for port, svc, banner in sorted(open_ports_result):
            tbl.add_row(str(port), svc, "OPEN", banner[:45] or "-")
        console.print("\n"); console.print(tbl)
        session.add_result("Network", "Port Scanner", ip,
                           "Done", f"{len(open_ports_result)} open ports")
    else:
        console.print("[yellow]  No open ports found in the specified range.[/yellow]")

    input("\n  Press Enter to return...")

# ─── Banner Grabber ───────────────────────────────────────────────────────────
def banner_grabber(session):
    console.print(Panel.fit("[bold green]📡  BANNER GRABBER[/bold green]", border_style="green"))
    host = Prompt.ask("  Target host", default="scanme.nmap.org")
    port = IntPrompt.ask("  Port", default=80)

    console.print(f"\n  [cyan]Connecting to {host}:{port}...[/cyan]")
    try:
        s = socket.socket()
        s.settimeout(5)
        s.connect((host, port))
        probes = [b"HEAD / HTTP/1.0\r\n\r\n", b"\r\n", b"HELP\r\n"]
        for probe in probes:
            try:
                s.send(probe)
                banner = s.recv(1024).decode(errors="ignore")
                if banner.strip():
                    console.print(Panel(
                        f"[bold white]{banner[:800]}[/bold white]",
                        title=f"[green]Banner from {host}:{port}[/green]",
                        border_style="green"
                    ))
                    session.add_result("Network", "Banner Grabber", f"{host}:{port}", "Done", banner[:60])
                    break
            except:
                continue
        s.close()
    except Exception as e:
        console.print(f"[red]  [!] Error: {e}[/red]")

    input("\n  Press Enter to return...")

# ─── Ping Sweep ───────────────────────────────────────────────────────────────
def ping_sweep(session):
    console.print(Panel.fit("[bold green]📶  PING SWEEP[/bold green]", border_style="green"))
    target = Prompt.ask("  Host or CIDR range", default="192.168.1.0/24")

    alive = []
    param = "-n 1 -w 500" if platform.system().lower() == "windows" else "-c 1 -W 1"

    try:
        network = ipaddress.ip_network(target, strict=False)
        hosts   = list(network.hosts())
        if len(hosts) > 256:
            console.print("[yellow]  [!] Range too large, limiting to /24.[/yellow]")
            hosts = hosts[:254]
    except ValueError:
        hosts = [target]

    console.print(f"\n  [cyan]Pinging {len(hosts)} host(s)...[/cyan]\n")

    def _ping(ip):
        cmd = f"ping {param} {ip}"
        r = subprocess.run(cmd, shell=True, capture_output=True)
        if r.returncode == 0:
            with _lock: alive.append(str(ip))

    threads = [threading.Thread(target=_ping, args=(h,), daemon=True) for h in hosts]
    for t in threads: t.start()
    for t in threads: t.join()

    if alive:
        tbl = Table(title="[green]Live Hosts[/green]", box=box.SIMPLE, border_style="green")
        tbl.add_column("IP Address", style="bold yellow")
        tbl.add_column("Status",     style="bold green")
        for ip in sorted(alive): tbl.add_row(ip, "✔ Alive")
        console.print(tbl)
        session.add_result("Network", "Ping Sweep", target, "Done", f"{len(alive)} alive")
    else:
        console.print("[yellow]  No live hosts found.[/yellow]")

    input("\n  Press Enter to return...")

# ─── DNS Enumeration ──────────────────────────────────────────────────────────
def dns_enum(session):
    console.print(Panel.fit("[bold green]🌐  DNS ENUMERATION[/bold green]", border_style="green"))
    domain = Prompt.ask("  Domain", default="example.com")

    try:
        import dns.resolver
        record_types = ["A", "AAAA", "MX", "NS", "TXT", "SOA", "CNAME"]
        tbl = Table(title=f"[green]DNS Records for {domain}[/green]", box=box.ROUNDED, border_style="green")
        tbl.add_column("Type",   style="bold yellow", width=8)
        tbl.add_column("Record", style="bold white",  width=65)

        for rtype in record_types:
            try:
                answers = dns.resolver.resolve(domain, rtype, lifetime=5)
                for rdata in answers:
                    tbl.add_row(rtype, str(rdata))
            except:
                tbl.add_row(rtype, "[dim]No record[/dim]")

        console.print("\n"); console.print(tbl)
        session.add_result("Network", "DNS Enum", domain, "Done", "")
    except ImportError:
        # Fallback without dnspython
        try:
            ip = socket.gethostbyname(domain)
            console.print(f"\n  [green]A Record:[/green] {domain} → {ip}")
            session.add_result("Network", "DNS Lookup", domain, "Done", ip)
        except Exception as e:
            console.print(f"[red]  [!] {e}[/red]")

    input("\n  Press Enter to return...")

# ─── Traceroute ───────────────────────────────────────────────────────────────
def traceroute(session):
    console.print(Panel.fit("[bold green]🗺️   TRACEROUTE[/bold green]", border_style="green"))
    host = Prompt.ask("  Target host", default="8.8.8.8")

    cmd = f"traceroute -m 20 {host}" if platform.system().lower() != "windows" else f"tracert -h 20 {host}"
    console.print(f"\n  [cyan]Tracing route to {host}...[/cyan]\n")

    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=60)
        console.print(Panel(result.stdout or result.stderr, title=f"[green]Traceroute to {host}[/green]", border_style="green"))
        session.add_result("Network", "Traceroute", host, "Done", "")
    except Exception as e:
        console.print(f"[red]  [!] {e}[/red]")

    input("\n  Press Enter to return...")

# ─── Subnet Calculator ────────────────────────────────────────────────────────
def subnet_calc(session):
    console.print(Panel.fit("[bold green]🧮  SUBNET CALCULATOR[/bold green]", border_style="green"))
    cidr = Prompt.ask("  Enter CIDR notation", default="192.168.1.0/24")

    try:
        net = ipaddress.ip_network(cidr, strict=False)
        tbl = Table(title="[green]Subnet Info[/green]", box=box.ROUNDED, border_style="green")
        tbl.add_column("Field",  style="bold yellow", width=25)
        tbl.add_column("Value",  style="bold white",  width=40)

        hosts = list(net.hosts())
        tbl.add_row("Network Address",   str(net.network_address))
        tbl.add_row("Broadcast Address", str(net.broadcast_address))
        tbl.add_row("Subnet Mask",       str(net.netmask))
        tbl.add_row("Wildcard Mask",     str(net.hostmask))
        tbl.add_row("Total Hosts",       str(net.num_addresses))
        tbl.add_row("Usable Hosts",      str(len(hosts)))
        tbl.add_row("First Host",        str(hosts[0]) if hosts else "N/A")
        tbl.add_row("Last Host",         str(hosts[-1]) if hosts else "N/A")
        tbl.add_row("IP Version",        f"IPv{net.version}")
        tbl.add_row("Prefix Length",     f"/{net.prefixlen}")

        console.print("\n"); console.print(tbl)
        session.add_result("Network", "Subnet Calc", cidr, "Done", "")
    except Exception as e:
        console.print(f"[red]  [!] {e}[/red]")

    input("\n  Press Enter to return...")

# ─── Main Lab Runner ──────────────────────────────────────────────────────────
class NetworkLab:
    def __init__(self, session): self.session = session

    def run(self):
        TOOLS = {
            "1": ("Port Scanner",      port_scanner),
            "2": ("Banner Grabber",    banner_grabber),
            "3": ("Ping Sweep",        ping_sweep),
            "4": ("DNS Enumeration",   dns_enum),
            "5": ("Traceroute",        traceroute),
            "6": ("Subnet Calculator", subnet_calc),
        }
        while True:
            console.print(Panel.fit("[bold green]🌐  NETWORK SECURITY LAB[/bold green]", border_style="green"))
            tbl = Table(box=box.SIMPLE, show_header=False)
            tbl.add_column("OPT", style="bold yellow", width=5)
            tbl.add_column("TOOL", style="bold white")
            for k, (name, _) in TOOLS.items():
                tbl.add_row(k, name)
            tbl.add_row("0", "Back to Main Menu")
            console.print(tbl)

            choice = Prompt.ask("\n  Select tool")
            if choice == "0": break
            elif choice in TOOLS:
                TOOLS[choice][1](self.session)
            else:
                console.print("[red]  [!] Invalid option.[/red]")
