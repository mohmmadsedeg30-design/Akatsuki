#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Akatsuki — ASCII Banner & Intro
"""

import time
import random
from rich.console import Console
from rich.text import Text
from rich.panel import Panel
from rich.align import Align

console = Console()

AKATSUKI_LOGO = r"""
     :::     :::    :::     :::     :::::::::::  ::::::::  :::    ::: :::    ::: ::::::::::: 
    :+:     :+:   :+:    :+: :+:       :+:     :+:    :+: :+:    :+: :+:   :+:      :+:     
   +:+     +:+  +:+   +:+   +:+      +:+     +:+        +:+    +:+ +:+  +:+       +:+      
  +#++:++#++: +#+  +#++:++#++:      +#+     +#++:++#++ +#+    +:+ +#++:++        +#+       
 +#+     +#+ +#+  +#+     +#+      +#+            +#+ +#+    +#+ +#+  +#+       +#+        
#+#     #+# #+#  #+#     #+#      #+#     #+#    #+# #+#    #+# #+#   #+#      #+#        
###     ### ###  ###     ###  ###########  ########   ########  ###    ###     ###         
"""

AKATSUKI_LOGO_COMPACT = r"""
 █████╗ ██╗  ██╗ █████╗ ████████╗███████╗██╗   ██╗██╗  ██╗██╗
██╔══██╗██║ ██╔╝██╔══██╗╚══██╔══╝██╔════╝██║   ██║██║ ██╔╝██║
███████║█████╔╝ ███████║   ██║   ███████╗██║   ██║█████╔╝ ██║
██╔══██║██╔═██╗ ██╔══██║   ██║   ╚════██║██║   ██║██╔═██╗ ██║
██║  ██║██║  ██╗██║  ██║   ██║   ███████║╚██████╔╝██║  ██╗██║
╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝   ╚═╝   ╚══════╝ ╚═════╝ ╚═╝  ╚═╝╚═╝"""

CLOUD_ART = r"""
        ████████████████████████████████████████████████
      ██                                                ██
    ██    ██████╗ ██╗  ██╗ █████╗ ████████╗███████╗     ██
   ██    ██╔══██╗██║ ██╔╝██╔══██╗╚══██╔══╝██╔════╝      ██
   ██    ███████║█████╔╝ ███████║   ██║   ███████╗       ██
   ██    ██╔══██║██╔═██╗ ██╔══██║   ██║   ╚════██║       ██
   ██    ██║  ██║██║  ██╗██║  ██║   ██║   ███████║       ██
    ██   ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝   ╚═╝   ╚══════╝      ██
      ██    E T H I C A L   H A C K I N G   T O O L    ██
        ████████████████████████████████████████████████
"""

def show_banner():
    """Display the legendary Akatsuki banner"""
    # Animated intro
    colors = ["red", "bright_red", "dark_red"]
    
    console.print()
    
    # Print logo line by line with animation
    for line in AKATSUKI_LOGO_COMPACT.split('\n'):
        color = random.choice(["bold red", "bold bright_red"])
        console.print(f"[{color}]{line}[/{color}]")
        time.sleep(0.04)

    console.print()

    # Info panel
    console.print(Panel.fit(
        "[bold red]          ╔══════════════════════════════════════════╗\n"
        "          ║   ⚡  ETHICAL HACKING FRAMEWORK  ⚡         ║\n"
        "          ║   🔴  100+ Security Tools & Labs  🔴        ║\n"
        "          ║   🛡️   For Authorized Testing Only  🛡️       ║\n"
        "          ╚══════════════════════════════════════════╝[/bold red]\n\n"
        "[bold white]  Version[/bold white]  [cyan]3.0.0[/cyan]   "
        "[bold white]Author[/bold white]  [cyan]Akatsuki Team[/cyan]   "
        "[bold white]License[/bold white]  [cyan]MIT[/cyan]   "
        "[bold white]Python[/bold white]  [cyan]3.8+[/cyan]",
        border_style="red",
        title="[bold red]🔴 AKATSUKI[/bold red]",
        subtitle="[dim red]~ Pain leads to knowledge ~[/dim red]"
    ))

    # Warning
    console.print(
        "[bold yellow]  ⚠  WARNING:[/bold yellow] "
        "[white]This tool is for authorized penetration testing and education ONLY.[/white]\n"
        "[dim]  Unauthorized use against systems you don't own is illegal and unethical.[/dim]\n"
    )
