#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Akatsuki — Session Manager
"""

import datetime

class Session:
    def __init__(self):
        self.start_time = datetime.datetime.now()
        self.results    = []
        self.labs_done  = []

    def add_result(self, lab: str, tool: str, target: str, status: str, notes: str = ""):
        self.results.append({
            "time":   datetime.datetime.now().strftime("%H:%M:%S"),
            "lab":    lab,
            "tool":   tool,
            "target": target,
            "status": status,
            "notes":  notes,
        })
        if lab not in self.labs_done:
            self.labs_done.append(lab)

    def summary(self) -> dict:
        return {
            "start":      self.start_time.strftime("%Y-%m-%d %H:%M:%S"),
            "total_runs": len(self.results),
            "labs_done":  self.labs_done,
        }
