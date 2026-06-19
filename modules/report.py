#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Akatsuki — Report Generator
"""

import os
import json
import datetime
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt
from rich import box

console = Console()

class ReportGenerator:
    def __init__(self, session):
        self.session = session

    def generate(self):
        console.print(Panel.fit("[bold white]📊  SESSION REPORT GENERATOR[/bold white]", border_style="white"))

        if not self.session.results:
            console.print("[yellow]  No activities recorded in this session.[/yellow]")
            input("\n  Press Enter to return...")
            return

        # Display summary table
        tbl = Table(
            title="[white]Session Activity Report[/white]",
            box=box.ROUNDED, border_style="white"
        )
        tbl.add_column("TIME",   style="dim",         width=10)
        tbl.add_column("LAB",    style="bold cyan",   width=15)
        tbl.add_column("TOOL",   style="bold white",  width=25)
        tbl.add_column("TARGET", style="yellow",      width=25)
        tbl.add_column("STATUS", style="bold green",  width=12)
        tbl.add_column("NOTES",  style="dim",         width=20)

        for r in self.session.results:
            tbl.add_row(
                r.get("time","?"),
                r.get("lab","?"),
                r.get("tool","?"),
                r.get("target","?")[:25],
                r.get("status","?"),
                r.get("notes","")[:20]
            )

        console.print("\n"); console.print(tbl)

        # Stats
        summary = self.session.summary()
        console.print(Panel(
            f"[bold white]Session Start:[/bold white]  {summary['start']}\n"
            f"[bold white]Total Actions:[/bold white]  {summary['total_runs']}\n"
            f"[bold white]Labs Used:[/bold white]      {', '.join(summary['labs_done']) or 'None'}",
            title="[white]Summary[/white]", border_style="dim"
        ))

        # Save option
        save = Prompt.ask("\n  Save report to file?", choices=["yes","no"], default="yes")
        if save == "yes":
            os.makedirs("reports", exist_ok=True)
            ts   = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            path = f"reports/akatsuki_report_{ts}.json"

            report = {
                "tool":    "Akatsuki v2.0",
                "session": summary,
                "results": self.session.results
            }
            with open(path, "w") as f:
                json.dump(report, f, indent=2)

            console.print(f"\n  [bold green]  Report saved: {path}[/bold green]")

        input("\n  Press Enter to return...")
